"""
Генератор ігрових assets для Flappy Bird.
Створює всі графічні елементи програмно через pygame.
"""

import pygame
import os
import math

ASSETS_DIR = os.path.join(os.path.dirname(__file__), "assets")


def ensure_dir():
    os.makedirs(ASSETS_DIR, exist_ok=True)


def draw_bird(surface, x, y, angle=0):
    """Малює пташку з деталями."""
    # Тіло
    pygame.draw.ellipse(surface, (255, 220, 0), (x - 18, y - 12, 36, 24))
    # Крило
    pygame.draw.ellipse(surface, (255, 180, 0), (x - 8, y - 4, 20, 12))
    # Черево
    pygame.draw.ellipse(surface, (255, 240, 150), (x - 6, y + 2, 18, 10))
    # Голова
    pygame.draw.circle(surface, (255, 220, 0), (x + 12, y - 6), 14)
    # Дзьоб
    pygame.draw.polygon(surface, (255, 140, 0), [
        (x + 22, y - 8), (x + 32, y - 4), (x + 22, y - 2)
    ])
    # Очі
    pygame.draw.circle(surface, (255, 255, 255), (x + 16, y - 10), 6)
    pygame.draw.circle(surface, (30, 30, 30), (x + 18, y - 10), 3)
    pygame.draw.circle(surface, (255, 255, 255), (x + 19, y - 12), 1)


def generate_bird_frames():
    """Генерує 3 кадри анімації пташки."""
    ensure_dir()
    wing_positions = [
        ("bird_up.png", -8),
        ("bird_mid.png", 0),
        ("bird_down.png", 8),
    ]
    for filename, wing_offset in wing_positions:
        surf = pygame.Surface((60, 50), pygame.SRCALPHA)
        # Тіло
        pygame.draw.ellipse(surf, (255, 220, 0), (8, 15, 36, 24))
        # Крило з позицією
        pygame.draw.ellipse(surf, (255, 160, 0), (10, 18 + wing_offset, 22, 12))
        # Черево
        pygame.draw.ellipse(surf, (255, 240, 150), (12, 28, 18, 10))
        # Голова
        pygame.draw.circle(surf, (255, 220, 0), (40, 18), 14)
        # Дзьоб
        pygame.draw.polygon(surf, (255, 140, 0), [
            (50, 14), (60, 18), (50, 22)
        ])
        # Оченята
        pygame.draw.circle(surf, (255, 255, 255), (44, 14), 6)
        pygame.draw.circle(surf, (20, 20, 20), (46, 14), 3)
        pygame.draw.circle(surf, (255, 255, 255), (47, 12), 1)
        # Хвіст
        pygame.draw.polygon(surf, (255, 180, 0), [
            (8, 20), (0, 14), (0, 30), (8, 30)
        ])
        pygame.image.save(surf, os.path.join(ASSETS_DIR, filename))
    print("✓ Bird frames generated")


def generate_pipe():
    """Генерує текстуру труби."""
    ensure_dir()
    width, height = 80, 400
    surf = pygame.Surface((width, height), pygame.SRCALPHA)

    # Основа труби - градієнт зеленого
    for i in range(height):
        ratio = i / height
        r = int(30 + 20 * ratio)
        g = int(160 + 30 * ratio)
        b = int(30 + 10 * ratio)
        pygame.draw.rect(surf, (r, g, b), (5, i, width - 10, 1))

    # Бічні смуги (3D ефект)
    pygame.draw.rect(surf, (80, 200, 80), (5, 0, 12, height))
    pygame.draw.rect(surf, (20, 100, 20), (width - 17, 0, 12, height))

    # Шапка труби
    cap_color = (60, 180, 60)
    cap_dark = (20, 120, 20)
    cap_light = (120, 220, 120)
    pygame.draw.rect(surf, cap_color, (0, 0, width, 50))
    pygame.draw.rect(surf, cap_light, (0, 0, width, 6))
    pygame.draw.rect(surf, cap_dark, (0, 44, width, 6))
    pygame.draw.rect(surf, cap_light, (4, 0, 8, 50))
    pygame.draw.rect(surf, cap_dark, (width - 12, 0, 8, 50))

    pygame.image.save(surf, os.path.join(ASSETS_DIR, "pipe.png"))
    print("✓ Pipe generated")


def generate_background():
    """Генерує фон гри."""
    ensure_dir()
    width, height = 400, 600
    surf = pygame.Surface((width, height))

    # Небо - градієнт
    for y in range(height - 100):
        ratio = y / (height - 100)
        r = int(100 + 55 * ratio)
        g = int(180 + 40 * ratio)
        b = int(255 - 30 * ratio)
        pygame.draw.rect(surf, (r, g, b), (0, y, width, 1))

    # Хмари
    cloud_positions = [(60, 80), (200, 50), (320, 110), (130, 160), (270, 200)]
    for cx, cy in cloud_positions:
        for dx, dy, r in [(0, 0, 28), (-22, 8, 20), (22, 8, 20), (-10, 14, 18), (10, 14, 18)]:
            pygame.draw.circle(surf, (255, 255, 255, 200), (cx + dx, cy + dy), r)

    # Земля
    ground_y = height - 100
    pygame.draw.rect(surf, (220, 180, 100), (0, ground_y, width, 100))
    pygame.draw.rect(surf, (100, 200, 80), (0, ground_y, width, 20))

    # Трава деталі
    for x in range(0, width, 15):
        h = 8 + (x % 3) * 4
        pygame.draw.polygon(surf, (60, 170, 50), [
            (x, ground_y + 20),
            (x + 5, ground_y + 20 - h),
            (x + 10, ground_y + 20)
        ])

    pygame.image.save(surf, os.path.join(ASSETS_DIR, "background.png"))
    print("✓ Background generated")


def generate_ground():
    """Генерує текстуру землі."""
    ensure_dir()
    width, height = 400, 100
    surf = pygame.Surface((width, height))

    # Земля
    pygame.draw.rect(surf, (220, 180, 100), (0, 0, width, height))
    # Трава зверху
    pygame.draw.rect(surf, (100, 200, 80), (0, 0, width, 20))
    # Текстура піску
    for i in range(0, width, 20):
        for j in range(20, height, 20):
            pygame.draw.rect(surf, (200, 160, 80), (i + 2, j + 2, 16, 16))
    # Трава детально
    for x in range(0, width, 12):
        h = 6 + (x % 4) * 3
        pygame.draw.polygon(surf, (60, 170, 50), [
            (x, 20), (x + 4, 20 - h), (x + 8, 20)
        ])

    pygame.image.save(surf, os.path.join(ASSETS_DIR, "ground.png"))
    print("✓ Ground generated")


def generate_all():
    """Генерує всі assets."""
    pygame.init()
    pygame.display.set_mode((1, 1), pygame.NOFRAME)

    print("Генерація assets...")
    generate_bird_frames()
    generate_pipe()
    generate_background()
    generate_ground()
    print("✓ Всі assets створено!")

    pygame.quit()


if __name__ == "__main__":
    generate_all()
