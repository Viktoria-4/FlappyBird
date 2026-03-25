"""
Класи для фону та землі.
Фон статичний, земля прокручується (parallax).
"""

import pygame
import os
from settings import *


class Background:
    """Статичний фон гри."""

    def __init__(self):
        path = os.path.join(ASSETS_DIR, "background.png")
        img  = pygame.image.load(path).convert()
        self.image = pygame.transform.scale(img, (SCREEN_WIDTH, SCREEN_HEIGHT))

    def draw(self, screen: pygame.Surface):
        screen.blit(self.image, (0, 0))


class Ground:
    """
    Рухома смуга землі внизу екрану.
    Два однакових зображення чергуються для ефекту нескінченного руху.
    """

    def __init__(self):
        path = os.path.join(ASSETS_DIR, "ground.png")
        img  = pygame.image.load(path).convert()
        self.image  = pygame.transform.scale(img, (SCREEN_WIDTH, GROUND_HEIGHT))
        self.y      = SCREEN_HEIGHT - GROUND_HEIGHT
        self.offset = 0.0

    def reset(self):
        self.offset = 0.0

    def update(self):
        self.offset = (self.offset + GROUND_SPEED) % SCREEN_WIDTH

    def draw(self, screen: pygame.Surface):
        # Малюємо два тайли поруч для плавної прокрутки
        x1 = -self.offset
        x2 = x1 + SCREEN_WIDTH
        screen.blit(self.image, (x1, self.y))
        screen.blit(self.image, (x2, self.y))
