# Environment binding prototype

`binding_prototype.py` holds the binding rules and one known-good example. The library holds meanings. The build document holds duties. Blank records live in `environments/templates/`. The README in that folder is the fill order.

## Prove the rules

From the repository root, run this command:

```bash
python3 environment-binding/binding_prototype.py
```

The command builds the example with `valid_binding`. Then it runs `validate_binding` on that example. A pass has zero errors on the example.

Then the command changes one fact at a time. Each change must produce an error. A missed change means the rules are wrong.

Then the command calls `propose_layout`, `propose_scale`, and `slice_for_natural_language`.

- A layout stays withheld until the question set has two answers.
- A layout stays unapplied.
- A scale proposal past the quota stays unapplied.
- The natural-language slice includes released gold only.
- The slice has no secret handle.

The last line of a pass is `prototype passed`.

Exit 0 means the rules caught every named failure mode. Exit 1 means the example failed, or the rules missed a named failure mode.

## Keep environment facts out of this file

1. Read the [fill order and validation rules](../environments/templates/README.md).
2. Copy `environments/templates/` to a directory with the environment ID.
3. Fill the copy. Leave this module as the example and the rules.

## What calls this module

The [template checker](../environments/templates/check_templates.py) loads this file by path. It uses `valid_binding` to fill a copy in memory. With `--dir`, it reads the supplied records instead. The checker compares record IDs and revisions, including the separate layout proposal. It calls `validate_binding` for the 15 binding sections.

This folder has no `__init__.py` file. A caller loads the file by path.

## When the template check fails

1. If a `FILL` slot remains, fill that slot.
2. If no `FILL` slot remains, read the printed errors.
3. If the records disagree with the environment, correct the records.
4. If the rules disagree with the library or the build document, correct this module.
5. Before you copy the records onto the blackboard, run `python3 environments/templates/check_templates.py --dir environments/your-id`.
