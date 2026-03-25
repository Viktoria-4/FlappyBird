"""
Клас Pipe — пара труб (верхня + нижня).
Відповідає за рух, рендер і перевірку колізій з пташкою.
"""

import random
import pygame
import os
from settings import *


class Pipe:
    """Одна пара труб що рухається зліва направо."""

    def __init__(self, x: float):
        self.x       = x
        self.passed  = False          # чи вже пташка пролетіла
        self.scored  = False          # чи вже нарахували очко
        self._load_sprite()
        self._randomize_gap()

    # ── Ініціалізація ──────────────────────────────────────────────────────────
    def _load_sprite(self):
        path = os.path.join(ASSETS_DIR, "pipe.png")
        self._pipe_img = pygame.image.load(path).convert_alpha()
        # Масштабуємо до потрібної ширини
        orig_w, orig_h = self._pipe_img.get_size()
        scale = PIPE_WIDTH / orig_w
        new_h = int(orig_h * scale)
        self._pipe_img = pygame.transform.scale(self._pipe_img, (PIPE_WIDTH, new_h))

    def _randomize_gap(self):
        """Випадкова позиція проміжку між трубами."""
        self.gap_top = random.randint(PIPE_MIN_HEIGHT, PIPE_MAX_HEIGHT)
        self.gap_bot = self.gap_top + PIPE_GAP

    # ── Оновлення ─────────────────────────────────────────────────────────────
    def update(self):
        self.x -= PIPE_SPEED

    def is_off_screen(self) -> bool:
        return self.x + PIPE_WIDTH < 0

    # ── Колізії ───────────────────────────────────────────────────────────────
    def collides_with(self, bird) -> bool:
        """Перевіряє зіткнення з пташкою через rect-тест."""
        top_rect = pygame.Rect(int(self.x), 0, PIPE_WIDTH, self.gap_top)
        bot_rect = pygame.Rect(int(self.x), self.gap_bot,
                               PIPE_WIDTH, SCREEN_HEIGHT - self.gap_bot)
        bird_rect = bird.rect.inflate(-10, -10)   # трохи зменшуємо для чесного хіту
        return top_rect.colliderect(bird_rect) or bot_rect.colliderect(bird_rect)

    def bird_passed(self, bird_x: float) -> bool:
        """Пташка пролетіла правий край труби."""
        if not self.scored and bird_x > self.x + PIPE_WIDTH:
            self.scored = True
            return True
        return False

    # ── Рендер ────────────────────────────────────────────────────────────────
    def draw(self, screen: pygame.Surface):
        img_h = self._pipe_img.get_height()

        # Верхня труба (перевернута)
        top_img = pygame.transform.flip(self._pipe_img, False, True)
        # Малюємо стільки разів, щоб покрити висоту
        y = 0
        while y < self.gap_top:
            draw_y = self.gap_top - img_h + (y - (self.gap_top - img_h) // img_h * img_h)
            screen.blit(top_img, (int(self.x), draw_y))
            y += img_h
        # Простіше: малюємо один шматок на верхівці
        screen.blit(top_img, (int(self.x), self.gap_top - img_h))

        # Нижня труба
        screen.blit(self._pipe_img, (int(self.x), self.gap_bot))

    def _draw_pipe_segment(self, screen, flipped: bool, rect: pygame.Rect):
        img = pygame.transform.flip(self._pipe_img, False, flipped) if flipped else self._pipe_img
        screen.blit(img, rect)


class PipeManager:
    """Керує списком труб: створює, оновлює, видаляє."""

    def __init__(self):
        self.pipes: list[Pipe] = []
        self._spawn_timer = 0
        self._first_pipe_x = SCREEN_WIDTH + 100

    def reset(self):
        self.pipes.clear()
        self._spawn_timer = 0
        # Перша труба одразу
        self.pipes.append(Pipe(self._first_pipe_x))

    def update(self) -> int:
        """
        Оновлює всі труби.
        Повертає кількість нарахованих очок за цей кадр.
        """
        points = 0
        for pipe in self.pipes:
            pipe.update()

        # Нові труби
        if self.pipes:
            last_x = self.pipes[-1].x
            if last_x <= SCREEN_WIDTH - PIPE_SPAWN_DIST:
                self.pipes.append(Pipe(SCREEN_WIDTH + 10))

        # Видаляємо труби поза екраном
        self.pipes = [p for p in self.pipes if not p.is_off_screen()]

        return points

    def check_score(self, bird_x: float) -> int:
        """Перевіряє, чи пташка пролетіла через трубу."""
        points = 0
        for pipe in self.pipes:
            if pipe.bird_passed(bird_x):
                points += 1
        return points

    def check_collision(self, bird) -> bool:
        for pipe in self.pipes:
            if pipe.collides_with(bird):
                return True
        return False

    def draw(self, screen: pygame.Surface):
        for pipe in self.pipes:
            pipe.draw(screen)
