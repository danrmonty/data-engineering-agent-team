"""Keep local links in the specification usable after file and heading moves."""

from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]


class DocumentationTests(unittest.TestCase):
    def test_local_links(self):
        documents = [ROOT / "README.md", ROOT / "docs/FIRST-PRINCIPLES.md"]
        for folder in (
            "docs", "library", "skills", "reference", "environment-binding", "environments/templates",
            "builds", "terms", "tests", "rollout",
        ):
            documents.extend((ROOT / folder).rglob("*.md"))
        for document in documents:
            for link in re.findall(r"\]\(([^)\s]+)\)", document.read_text()):
                url = urlsplit(link)
                if url.scheme or url.netloc:
                    continue
                with self.subTest(document=str(document.relative_to(ROOT)), link=link):
                    target = document.parent / unquote(url.path) if url.path else document
                    self.assertTrue(target.exists(), f"Missing link target: {target}")
                    if url.fragment and target.suffix == ".md":
                        headings = re.findall(r"^#+ (.+)$", target.read_text(), re.MULTILINE)
                        anchors = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}
                        self.assertIn(unquote(url.fragment), anchors)
