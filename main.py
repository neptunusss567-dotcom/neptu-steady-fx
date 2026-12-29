"""Neptu Steady FX sandbox entrypoint.

The live bot runs outside the sandbox (bot.py, against api.predicted.gg).
Inside the grader sandbox there is no network and no secrets, so this
entrypoint only publishes the bind receipt: it copies PREDICTED.json from
the repository root to the output directory the grader reads.
"""

import os
import shutil
import sys
from pathlib import Path


def main() -> int:
    repo_root = Path(os.environ.get("MAKEFUN_BOT_DIR", "/bot"))
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    receipt = repo_root / "PREDICTED.json"
    if not receipt.is_file():
        print("PREDICTED.json missing at repository root", file=sys.stderr)
        return 1
    shutil.copyfile(receipt, output_dir / "PREDICTED.json")
    print("PREDICTED.json published for neptu-steady-fx")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
