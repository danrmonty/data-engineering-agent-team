"""Exercise the filled-record CLI with real YAML files, one defect at a time."""

import runpy
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import yaml


TEMPLATES = Path(__file__).resolve().parents[1] / "environments" / "templates"
CHECKER = TEMPLATES / "check_templates.py"
checker = runpy.run_path(str(CHECKER))
proto = checker["proto"]


class BindingTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.directory = Path(temp.name)
        example = proto.valid_binding()
        self.records = {}
        self.paths = {}
        for template in TEMPLATES.glob("*.yaml"):
            record = yaml.safe_load(template.read_text())
            section = record["section"]
            record["environment_id"] = example["identity"]["environment_id"]
            record["revision"] = example["revision"]
            if section == "layout_proposal":
                record["body"]["object"] = example["object_directory"]["objects"][0]["name"]
            else:
                record["body"] = checker["overlay"](record["body"], example[section])
            self.records[section] = record
            self.paths[section] = self.directory / template.name

    def check_directory(self, expected):
        for section, record in self.records.items():
            self.paths[section].write_text(yaml.safe_dump(record))
        result = subprocess.run(
            [sys.executable, "-B", str(CHECKER), "--dir", str(self.directory)],
            capture_output=True, text=True,
        )
        output = result.stdout + result.stderr
        self.assertNotIn("Traceback", output)
        self.assertEqual(result.returncode, expected, output)
        return output

    def rejected(self, section, field, reason):
        output = self.check_directory(1)
        terms = (self.paths[section].name, field, reason)
        self.assertTrue(
            any(all(term in line for term in terms) for line in output.splitlines()),
            f"expected {terms} in one diagnostic:\n{output}",
        )

    def test_filled_directory(self):
        self.check_directory(0)

    def test_missing_ids_even_when_all_agree(self):
        for record in self.records.values():
            del record["environment_id"]
        self.rejected("identity", "environment_id", "required")

    def test_blank_revisions_even_when_all_agree(self):
        for record in self.records.values():
            record["revision"] = "  "
        self.rejected("guardrails", "revision", "required")

    def test_identity_body_requires_id(self):
        del self.records["identity"]["body"]["environment_id"]
        self.rejected("identity", "body.environment_id", "required")

    def test_identity_body_disagrees_with_all_headers(self):
        self.records["identity"]["body"]["environment_id"] = "other"
        self.rejected("identity", "body.environment_id", "match")

    def test_one_binding_revision_differs(self):
        self.records["retention"]["revision"] = "other"
        self.rejected("retention", "revision", "match")

    def test_one_binding_id_differs(self):
        self.records["connections"]["environment_id"] = "other"
        self.rejected("connections", "environment_id", "match")

    def test_layout_metadata_required(self):
        record = self.records["layout_proposal"]
        for field, value in (("environment_id", None), ("revision", [])):
            with self.subTest(field=field), patch.dict(record, {field: value}):
                self.rejected("layout_proposal", field, "required")

    def test_layout_metadata_must_match(self):
        record = self.records["layout_proposal"]
        for field in ("environment_id", "revision"):
            with self.subTest(field=field), patch.dict(record, {field: "other"}):
                self.rejected("layout_proposal", field, "match")

    def test_second_connection_dialect(self):
        items = self.records["connections"]["body"]["items"]
        items.append(dict(items[0], name="second", dialect="spark"))
        self.rejected("connections", "items[1].dialect", "match")

    def test_sql_dialect(self):
        self.records["sql_standards"]["body"]["dialect"] = "spark"
        self.rejected("sql_standards", "dialect", "match")

    def test_wrong_standing_seat(self):
        self.records["guardrails"]["body"]["writer"] = "architect"
        self.rejected("guardrails", "writer", "data_product_owner")

    def test_layout_requires_designated_writer(self):
        body = self.records["layout_proposal"]["body"]
        body.pop("writer", None)
        self.rejected("layout_proposal", "writer", "platform_engineer")
        body["writer"] = "architect"
        self.rejected("layout_proposal", "writer", "platform_engineer")

    def test_missing_row_limit(self):
        del self.records["guardrails"]["body"]["row_limit"]
        self.rejected("guardrails", "row_limit", "required")

    def test_bad_body_does_not_hide_other_record_errors(self):
        self.records["audit_log"]["body"] = []
        del self.records["guardrails"]["body"]["row_limit"]
        output = self.check_directory(1)
        self.assertIn("10-audit-log.yaml: body: mapping required", output)
        self.assertIn("03-guardrails.yaml: body.row_limit", output)

    def test_prototype_requires_revision(self):
        binding = proto.valid_binding()
        del binding["revision"]
        self.assertTrue(any("revision" in error for error in proto.validate_binding(binding)))

    def test_required_fields_by_section(self):
        for section, field in (
            ("identity", "timezone"), ("connections", "blackboard_ref"),
            ("sql_standards", "linter"), ("name_map", "entries"),
            ("retention", "quarantine_days"), ("query_log", "cadence"),
            ("alarm_routes", "payload"), ("scaling", "pools"),
            ("audit_log", "destination"), ("incident_index", "ref"),
            ("quality", "sampling"), ("object_directory", "objects"),
            ("metric_store", "entries"), ("reader_registry", "readers"),
            ("layout_proposal", "object"),
        ):
            body = self.records[section]["body"]
            with self.subTest(section=section), patch.dict(body):
                del body[field]
                self.rejected(section, field, "required")

    def test_malformed_fields(self):
        for section, field, value, reason in (
            ("connections", "items", [None], "mapping"),
            ("alarm_routes", "routes", [{"symptom": []}], "symptom"),
            ("quality", "sampling", "wrong", "mapping"),
            ("scaling", "measurements", [{}], "string"),
            ("guardrails", "row_limit", True, "integer"),
            ("audit_log", "writer", {}, "platform_engineer"),
            ("layout_proposal", "applied", "false", "false"),
        ):
            body = self.records[section]["body"]
            with self.subTest(section=section, field=field), patch.dict(body, {field: value}):
                self.rejected(section, field, reason)

    def test_missing_approved_id(self):
        del self.records["reader_registry"]["body"]["readers"][0]["approved_id"]
        self.rejected("reader_registry", "readers[0].approved_id", "required")

    def test_bootstrap_id_must_name_metric(self):
        self.records["reader_registry"]["body"]["readers"][0]["approved_id"] = "bootstrap://other_metric"
        self.rejected("reader_registry", "readers[0].approved_id", "bootstrap")

    def test_served_text_must_match_cited_text(self):
        self.records["metric_store"]["body"]["entries"][0]["served_text"] = (
            "Count of service events plus returns."
        )
        self.rejected("metric_store", "entries[0].served_text", "cited text")

    def test_missing_cited_text(self):
        self.records["metric_store"]["body"]["entries"][0]["cited_text"] = ""
        self.rejected("metric_store", "entries[0].cited_text", "required")

    def test_reader_approved_id_must_match_store(self):
        self.records["reader_registry"]["body"]["readers"][0]["approved_id"] = (
            "metric://service_event_count@2"
        )
        self.rejected("reader_registry", "readers[0].approved_id", "metric-store")

    def test_missing_released(self):
        del self.records["object_directory"]["body"]["objects"][0]["released"]
        self.rejected("object_directory", "objects[0].released", "required")

    def test_non_boolean_released(self):
        for value in ("false", 1):
            with self.subTest(value=value):
                self.records["object_directory"]["body"]["objects"][0]["released"] = value
                self.rejected("object_directory", "objects[0].released", "Boolean")

    def test_only_explicitly_released_gold_is_visible(self):
        objects = self.records["object_directory"]["body"]["objects"]
        objects[0]["released"] = False
        objects.append(dict(objects[0], name="silver", layer="silver", released=True))
        objects.append(dict(objects[0], name="live", released=True))
        self.check_directory(0)
        binding, errors = checker["assemble"](checker["load_records"](self.directory))
        self.assertEqual(errors, [])
        # The slice must also fail closed if a caller bypasses validation.
        binding["object_directory"]["objects"].append(dict(objects[0], released="false"))
        visible = proto.slice_for_natural_language(binding)["objects"]
        self.assertEqual([obj["name"] for obj in visible], ["live"])
