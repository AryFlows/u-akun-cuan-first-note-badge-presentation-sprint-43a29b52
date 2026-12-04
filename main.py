#!/usr/bin/env python3
"""FIRST NOTE Badge Sprint runner: publish the bundled Detail Passport image."""
import os
import shutil
import sys
from pathlib import Path


def clear_contents(out_dir):
    """Remove everything inside out_dir, never out_dir itself.

    The grader mounts /output as a volume, so removing the directory
    itself would fail; only its children are cleared.
    """
    for child in out_dir.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()


def main():
    # Resolve the bundled asset next to this script, not the cwd,
    # so the runner works from any working directory.
    asset = Path(__file__).resolve().parent / "entry.png"
    if not asset.is_file():
        print(f"missing bundled asset: {asset}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    clear_contents(out_dir)
    # Publish atomically: copy to a temp name, then rename into place.
    tmp = out_dir / ".entry.png.tmp"
    shutil.copyfile(asset, tmp)
    os.replace(tmp, out_dir / "entry.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())
