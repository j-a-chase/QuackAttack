################################################################################
# Author: James A. Chase
# Date: 2026-12-19
# File: sound_manager.py
# Description: Manages sound generation and timing.
################################################################################

# imports
from pathlib import Path
import pygame

class SoundManager:
    """
    Handles sound generation and tracking for QuackAttack
    """
    def __init__(self, sound_path: Path):
        pygame.mixer.init()
        pygame.mixer.set_num_channels(32)

        self.sound = pygame.mixer.Sound(str(sound_path))

    def play(self) -> None:
        self.sound.play()

    def close(self) -> None:
        pygame.mixer.quit()

if __name__ == '__main__':
    assert False, "This file is not intended to be run directly."
