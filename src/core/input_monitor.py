################################################################################
# Author: James A. Chase
# Date: 2026-12-19
# File: input_monitor.py
# Description: Listens for keyboard or mouse input to play a *quack* SE
################################################################################

# imports
from .sound_manager import SoundManager

from pynput import keyboard, mouse

class InputMonitor:
    """
    Handles listening for input to play the quack sound effect.
    """
    def __init__(self, sound_manager: SoundManager) -> None:
        self.sm = sound_manager
        self.enabled = True

        self.keyboard_listener = keyboard.Listener(
            on_press=self._on_key_press
        )

        self.mouse_listener = mouse.Listener(
            on_click=self._on_mouse_click
        )

    def _on_key_press(self, key) -> None:
        if self.enabled:
            self.sm.play()

    def _on_mouse_click(self, x, y, button, pressed) -> None:
        if self.enabled and pressed:
            self.sm.play()

    def start(self) -> None:
        self.keyboard_listener.start()
        self.mouse_listener.start()

    def stop(self) -> None:
        self.keyboard_listener.stop()
        self.mouse_listener.stop()

    def toggle(self) -> bool:
        self.enabled = not self.enabled
        return self.enabled

if __name__ == '__main__':
    assert False, "This file is not intended to be run directly."
