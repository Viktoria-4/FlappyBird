"""
Клас Bird — пташка гравця.
Відповідає за фізику руху, анімацію спрайтів і колізії.
"""

import pygame
import os
from settings import *


class Bird:
    """Пташка гравця з анімацією та фізикою."""

    FRAMES = ["bird_up.png", "bird_mid.png", "bird_down.png"]

    def __init__(self):
        self._load_sprites()
        self.reset()

    # ── Ініціалізація ──────────────────────────────────────────────────────────
    def _load_sprites(self):
        """Завантажує спрайти пташки."""
        self.sprites = []
        for name in self.FRAMES:
            path = os.path.join(ASSETS_DIR, name)
            img = pygame.image.load(path).convert_alpha()
            self.sprites.append(img)
        self.rect = self.sprites[0].get_rect()

    def reset(self):
        """Скидає стан пташки до початкового."""
        self.x        = float(BIRD_START_X)
        self.y        = float(BIRD_START_Y)
        self.velocity = 0.0
        self.angle    = 0.0
        self.alive    = True

        # Анімація
        self._frame_idx   = 0
        self._frame_timer = 0

        self._update_rect()

    # ── Оновлення ─────────────────────────────────────────────────────────────
    def update(self):
        """Фізика та анімація за один кадр."""
        if not self.alive:
            return
        self._apply_gravity()
        self._animate()
        self._update_angle()
        self._update_rect()

    def _apply_gravity(self):
        self.velocity = min(self.velocity + GRAVITY, MAX_FALL_SPEED)
        self.y += self.velocity

    def _animate(self):
        self._frame_timer += 1
        if self._frame_timer >= BIRD_FRAME_DELAY:
            self._frame_timer = 0
            self._frame_idx   = (self._frame_idx + 1) % len(self.sprites)

    def _update_angle(self):
        """Нахиляє пташку залежно від швидкості."""
        target = self.velocity * 4
        target = max(MAX_UP_ANGLE, min(MAX_DOWN_ANGLE, target))
        # Плавна інтерполяція
        diff = target - self.angle
        self.angle += diff * 0.15

    def _update_rect(self):
        self.rect.center = (int(self.x), int(self.y))

    # ── Дія ───────────────────────────────────────────────────────────────────
    def flap(self):
        """Підйом при натисканні."""
        if self.alive:
            self.velocity = FLAP_STRENGTH
            self.angle    = MAX_UP_ANGLE

    def die(self):
        self.alive = False

    # ── Колізії ───────────────────────────────────────────────────────────────
    def get_mask(self) -> pygame.mask.Mask:
        """Повертає піксельну маску для точних колізій."""
        rotated = pygame.transform.rotate(self.sprites[self._frame_idx], -self.angle)
        return pygame.mask.from_surface(rotated)

    def get_rotated_image(self) -> pygame.Surface:
        return pygame.transform.rotate(self.sprites[self._frame_idx], -self.angle)

    def hits_ground(self) -> bool:
        return self.y + self.rect.height // 2 >= SCREEN_HEIGHT - GROUND_HEIGHT

    def hits_ceiling(self) -> bool:
        return self.y - self.rect.height // 2 <= 0

    # ── Рендер ────────────────────────────────────────────────────────────────
    def draw(self, screen: pygame.Surface):
        rotated = self.get_rotated_image()
        r = rotated.get_rect(center=(int(self.x), int(self.y)))
        screen.blit(rotated, r)
