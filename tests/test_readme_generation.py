"""Keep the public front page consistent with canonical code and metadata."""

import subprocess
import sys
from pathlib import Path


def test_readme_generated_fields_are_current() -> None:
    root = Path(__file__).resolve().parents[1]
    result = subprocess.run(
        [sys.executable, str(root / "tools/generate_readme.py"), "--check"],
        cwd=root,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
