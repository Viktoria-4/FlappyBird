"""
Клас UI — інтерфейс користувача.
Рахунок, рекорд, меню, екран смерті.
"""

import pygame
from settings import *


class UI:
    """Відповідає за відображення всіх UI-елементів."""

    def __init__(self):
        self._init_fonts()
        self.high_score = 0

    def _init_fonts(self):
        pygame.font.init()
        self.font_big   = pygame.font.SysFont("Arial", SCORE_FONT_SIZE, bold=True)
        self.font_med   = pygame.font.SysFont("Arial", UI_FONT_SIZE,    bold=True)
        self.font_small = pygame.font.SysFont("Arial", SMALL_FONT_SIZE)

    # ── Допоміжні методи ──────────────────────────────────────────────────────
    def _draw_text_centered(self, screen, text, font, color, y, shadow=True):
        if shadow:
            shadow_surf = font.render(text, True, BLACK)
            shadow_rect = shadow_surf.get_rect(center=(SCREEN_WIDTH // 2 + 2, y + 2))
            screen.blit(shadow_surf, shadow_rect)
        surf = font.render(text, True, color)
        rect = surf.get_rect(center=(SCREEN_WIDTH // 2, y))
        screen.blit(surf, rect)
        return rect

    def _draw_panel(self, screen, rect, color=(0, 0, 0, 150)):
        panel = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
        panel.fill(color)
        pygame.draw.rect(panel, WHITE, panel.get_rect(), 3, border_radius=12)
        screen.blit(panel, rect)

    # ── Рахунок під час гри ───────────────────────────────────────────────────
    def draw_score(self, screen: pygame.Surface, score: int):
        self._draw_text_centered(screen, str(score), self.font_big, WHITE, 60)

    # ── Головне меню ──────────────────────────────────────────────────────────
    def draw_menu(self, screen: pygame.Surface, high_score: int):
        self.high_score = high_score

        # Затемнення
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 100))
        screen.blit(overlay, (0, 0))

        # Панель
        panel = pygame.Rect(40, 140, SCREEN_WIDTH - 80, 300)
        self._draw_panel(screen, panel)

        self._draw_text_centered(screen, "🐦 FLAPPY BIRD",
                                  self.font_med, YELLOW, 180)
        self._draw_text_centered(screen, "Натисни ПРОБІЛ або ЛКМ",
                                  self.font_small, WHITE, 230)
        self._draw_text_centered(screen, "щоб почати",
                                  self.font_small, WHITE, 258)

        if high_score > 0:
            self._draw_text_centered(screen, f"Рекорд: {high_score}",
                                      self.font_small, YELLOW, 310)

        # Підказки управління
        controls_y = 470
        self._draw_text_centered(screen, "ПРОБІЛ / ЛКМ — політ",
                                  self.font_small, WHITE, controls_y)
        self._draw_text_centered(screen, "ESC — пауза",
                                  self.font_small, WHITE, controls_y + 26)

    # ── Пауза ─────────────────────────────────────────────────────────────────
    def draw_pause(self, screen: pygame.Surface, score: int):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 140))
        screen.blit(overlay, (0, 0))

        panel = pygame.Rect(60, 180, SCREEN_WIDTH - 120, 240)
        self._draw_panel(screen, panel)

        self._draw_text_centered(screen, "⏸ ПАУЗА", self.font_med, WHITE, 230)
        self._draw_text_centered(screen, f"Рахунок: {score}",
                                  self.font_small, YELLOW, 280)
        self._draw_text_centered(screen, "ESC — продовжити",
                                  self.font_small, WHITE, 320)
        self._draw_text_centered(screen, "R — рестарт",
                                  self.font_small, WHITE, 348)

    # ── Екран смерті ──────────────────────────────────────────────────────────
    def draw_death(self, screen: pygame.Surface, score: int, high_score: int):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 160))
        screen.blit(overlay, (0, 0))

        panel = pygame.Rect(30, 140, SCREEN_WIDTH - 60, 320)
        self._draw_panel(screen, panel, (30, 0, 0, 180))

        self._draw_text_centered(screen, "💀 ГРА ЗАКІНЧЕНА",
                                  self.font_med, RED, 190)

        new_record = score > 0 and score >= high_score
        self._draw_text_centered(screen, f"Рахунок: {score}",
                                  self.font_med, WHITE, 245)

        if new_record:
            self._draw_text_centered(screen, "🏆 НОВИЙ РЕКОРД!",
                                      self.font_small, YELLOW, 285)
        else:
            self._draw_text_centered(screen, f"Рекорд: {high_score}",
                                      self.font_small, YELLOW, 285)

        self._draw_text_centered(screen, "ПРОБІЛ / ЛКМ — знову",
                                  self.font_small, WHITE, 340)
        self._draw_text_centered(screen, "ESC — меню",
                                  self.font_small, WHITE, 368)
