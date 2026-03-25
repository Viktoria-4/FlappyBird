"""
main.py — точка входу в гру Flappy Bird.

Використання:
    python main.py

Залежності:
    pip install pygame
"""

import sys
import os

# Переконуємось, що assets існують
from generate_assets import generate_all
import pygame

pygame.mixer.init()

pygame.mixer.music.load("assets/sounds/bg.mp3")
pygame.mixer.music.play()
# Перевіряємо наявність assets
assets_dir = os.path.join(os.path.dirname(__file__), "assets")
required = ["bird_up.png", "bird_mid.png", "bird_down.png",
            "pipe.png", "background.png", "ground.png"]

missing = [f for f in required
           if not os.path.exists(os.path.join(assets_dir, f))]

if missing:
    print(f"Assets відсутні: {missing}")
    print("Генеруємо assets...")
    generate_all()
    print()

from game import Game

if __name__ == "__main__":
    game = Game()
    game.run()
