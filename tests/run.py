"""Run the same repository checks locally and in CI."""

from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = "environments/templates/check_templates.py"


def main() -> int:
    checks = (
        ("library/check_coverage.py",),
        ("environment-binding/binding_prototype.py",),
        (TEMPLATES,),
        (TEMPLATES, "--dir", "environments/templates"),
        ("tests/check_support.py",),
        ("rollout/check_agent_package.py",),
        ("-m", "unittest", "discover", "-s", "tests"),
    )
    for args in checks:
        print(f"\n> python3 {' '.join(args)}", flush=True)
        blank = (args[0] == TEMPLATES and "--dir" in args) or args == ("rollout/check_agent_package.py",)
        result = subprocess.run(
            [sys.executable, "-B", *args], cwd=ROOT, text=True, capture_output=blank
        )
        if blank:
            # argparse also exits 2. Require the template checker's own diagnostic.
            if result.returncode == 2 and result.stdout.startswith("not ready: ") and "FILL slot(s)" in result.stdout:
                print(result.stdout.splitlines()[0], "(expected rejection)")
                continue
            print(result.stdout, result.stderr, file=sys.stderr)
            print("Expected unfilled templates to exit 2 with FILL diagnostics.", file=sys.stderr)
            return 1
        if result.returncode:
            return 1
    print("\nAll repository checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
