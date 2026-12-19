################################################################################
# Author: James A. Chase
# Date: 2026-12-19
# File: main.py
# Description: Main program entry point.
################################################################################

# imports
from core import SoundManager, InputMonitor, TrayApplication

from pathlib import Path
import sys

if getattr(sys, "frozen", False):
    BASE = Path(sys._MEIPASS) # pyright: ignore[reportAttributeAccessIssue]
else:
    BASE = Path(__file__).resolve().parent

def main() -> None:
    """
    Main program entry point.
    """
    sound = SoundManager(BASE / "assets" / "quack.wav")
    monitor = InputMonitor(sound)

    app = TrayApplication(
        monitor,
        sound,
        BASE / "assets" / "ducklord.jpg"
    )

    app.run()

if __name__ == '__main__':
    main()
