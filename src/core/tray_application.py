################################################################################
# Author: James A. Chase
# Date: 2026-12-19
# File: tray_application.py
# Description: Allows for a system tray icon to be available while the 
#              application is running.
################################################################################

# imports
from .input_monitor import InputMonitor
from .sound_manager import SoundManager

from pathlib import Path

from pynput import keyboard
from PIL import Image
import pystray

class TrayApplication:
    """
    Creates a simple tray icon for managing QuackAttack while its running.
    """
    def __init__(
            self,
            input_monitor: InputMonitor,
            sound_manager: SoundManager,
            icon_path: Path
        ) -> None:
        """
        Initializer for TrayApplication.
        """
        self.input_monitor = input_monitor
        self.sound_manager = sound_manager

        image = Image.open(icon_path)

        self.icon = pystray.Icon(
            "Quack",
            image,
            "QuackAttack.exe",
            menu=pystray.Menu(
                pystray.MenuItem(
                    lambda item: (
                        "Disable Quacking"
                        if self.input_monitor.enabled
                        else "Enable Quacking"
                    ),
                    self.toggle
                ),
                pystray.MenuItem(
                    "Test Sound",
                    self.test_sound
                ),
                pystray.Menu.SEPARATOR,
                pystray.MenuItem(
                    "Exit",
                    self.exit
                )
            )
        )

        self.hotkey = keyboard.GlobalHotKeys({
            "<ctrl>+<alt>+q": self.toggle
        })

    def toggle(self, icon=None, item=None):
        self.input_monitor.toggle()
        self.icon.update_menu()

    def test_sound(self, icon=None, item=None):
        self.sound_manager.play()

    def exit(self, icon=None, item=None):
        self.icon.stop()

    def run(self):
        self.input_monitor.start()
        self.hotkey.start()

        try:
            self.icon.run()
        finally:
            self.hotkey.stop()
            self.input_monitor.stop()
            self.sound_manager.close()

if __name__ == '__main__':
    assert False, "This file is not intended to be run directly."
