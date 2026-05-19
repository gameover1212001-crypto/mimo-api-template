"""
Example: closed-loop refactor agent powered by MiMo V2.5.

Pipeline:
    1. Read a Python module from disk.
    2. Ask MiMo for a refactored version with rationale.
    3. Write the refactor to a new file.
    4. Run pytest on the new file (if a sibling test exists).
    5. Print a structured report.

Run:
    python examples/refactor_agent.py path/to/module.py
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from mimo.client import MimoClient, MimoError


SYSTEM_PROMPT = (
    "You are a senior Python engineer. Refactor the given module for clarity, "
    "smaller functions, and better naming. Preserve public API. "
    "Return ONLY the new code, no commentary."
)


def refactor(module_path: Path) -> Path:
    if not module_path.exists():
        raise MimoError(f"Module not found: {module_path}")

    source = module_path.read_text(encoding="utf-8")
    client = MimoClient.from_env()
    refactored = client.ask(
        f"Refactor this module:\n\n```python\n{source}\n```",
        system=SYSTEM_PROMPT,
        max_tokens=2048,
    )

    out = module_path.with_suffix(".refactored.py")
    out.write_text(refactored.strip() + "\n", encoding="utf-8")
    return out


def run_tests_for(module_path: Path) -> int:
    test_candidates = [
        module_path.parent / f"test_{module_path.stem}.py",
        module_path.parent.parent / "tests" / f"test_{module_path.stem}.py",
    ]
    test_file = next((p for p in test_candidates if p.exists()), None)
    if test_file is None:
        print("[i] no matching test file, skipping pytest")
        return 0
    return subprocess.call([sys.executable, "-m", "pytest", "-q", str(test_file)])


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: refactor_agent.py <path-to-module>")
        return 2

    module = Path(argv[1])
    out = refactor(module)
    print(f"[+] refactored module written to: {out}")

    rc = run_tests_for(module)
    print(f"[+] pytest exit code: {rc}")
    return rc


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
