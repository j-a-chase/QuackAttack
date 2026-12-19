################################################################################
# Author: James A. Chase
# Date: 2026-12-19
# File: package.py
# Description: A simple Python script for packaging the application.
################################################################################

# imports
from zipfile import ZipFile, ZIP_DEFLATED
from pathlib import Path
import shutil

SRC = Path(__file__).resolve().parent
DEST = SRC / "QuackAttack"

def main() -> None:
    """
    Main entry point for packaging.
    """
    print("Removing old build...")
    if DEST.exists():
        shutil.rmtree(DEST)

    print("Copying files...")
    DEST.mkdir()

    # copy start file
    shutil.copy2(SRC / "start.bat", DEST / "QuackAttack.bat")

    # copy the README
    shutil.copy2(SRC / "README.md", DEST / "README.md")

    # copy src/ dir
    shutil.copytree(SRC / "src", DEST / "src")

    # copy the runtime
    shutil.copytree(SRC / "runtime", DEST / "runtime")

    # remove __pycache__ dirs
    print("Cleaning up...")
    for cache in DEST.rglob("__pycache__"):
        shutil.rmtree(cache)

    # generate ZIP archive
    with ZipFile(SRC / "QuackAttack.zip", "w", ZIP_DEFLATED) as archive:
        for file in DEST.rglob("*"):
            archive.write(file, file.relative_to(DEST))

    print("Packaging completed.")

if __name__ == '__main__':
    main()
