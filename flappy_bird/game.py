"""
Клас Game — головний ігровий цикл.
Керує станами, подіями та оновленням усіх компонентів.
"""

import sys
import pygame

from settings import *
from bird   import Bird
from pipe   import PipeManager
from world  import Background, Ground
from ui     import UI


class Game:
    """
    Головний клас гри.
    Стани: menu → playing → dead / paused
    """

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()

        # Компоненти
        self.background   = Background()
        self.ground       = Ground()
        self.bird         = Bird()
        self.pipe_manager = PipeManager()
        self.ui           = UI()

        self.state      = STATE_MENU
        self.score      = 0
        self.high_score = 0

    # ── Запуск ────────────────────────────────────────────────────────────────
    def run(self):
        """Головний цикл гри."""
        while True:
            self._handle_events()
            self._update()
            self._draw()
            self.clock.tick(FPS)

    # ── Обробка подій ─────────────────────────────────────────────────────────
    def _handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self._quit()

            if event.type in (pygame.KEYDOWN, pygame.MOUSEBUTTONDOWN):
                self._handle_input(event)

    def _handle_input(self, event):
        is_space = (event.type == pygame.KEYDOWN and
                    event.key in (pygame.K_SPACE, pygame.K_UP, pygame.K_w))
        is_click = event.type == pygame.MOUSEBUTTONDOWN
        is_esc   = (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE)
        is_r     = (event.type == pygame.KEYDOWN and event.key == pygame.K_r)

        if self.state == STATE_MENU:
            if is_space or is_click:
                self._start_game()

        elif self.state == STATE_PLAYING:
            if is_space or is_click:
                self.bird.flap()
            if is_esc:
                self.state = STATE_PAUSED

        elif self.state == STATE_PAUSED:
            if is_esc:
                self.state = STATE_PLAYING
            if is_r:
                self._start_game()

        elif self.state == STATE_DEAD:
            if is_space or is_click:
                self._start_game()
            if is_esc:
                self.state = STATE_MENU

    # ── Ігрова логіка ─────────────────────────────────────────────────────────
    def _start_game(self):
        self.score = 0
        self.bird.reset()
        self.pipe_manager.reset()
        self.ground.reset()
        self.state = STATE_PLAYING

    def _update(self):
        if self.state == STATE_PLAYING:
            self._update_playing()
        elif self.state == STATE_MENU:
            self.ground.update()   # земля крутиться в меню
        # PAUSED і DEAD — нічого не оновлюємо

    def _update_playing(self):
        self.bird.update()
        self.ground.update()
        self.pipe_manager.update()

        # Рахунок
        self.score += self.pipe_manager.check_score(self.bird.x)

        # Перевірка смерті
        if (self.bird.hits_ground() or
                self.bird.hits_ceiling() or
                self.pipe_manager.check_collision(self.bird)):
            self._on_death()

    def _on_death(self):
        self.bird.die()
        if self.score > self.high_score:
            self.high_score = self.score
        self.state = STATE_DEAD

    # ── Рендер ────────────────────────────────────────────────────────────────
    def _draw(self):
        self.background.draw(self.screen)
        self.pipe_manager.draw(self.screen)
        self.ground.draw(self.screen)
        self.bird.draw(self.screen)

        if self.state == STATE_PLAYING:
            self.ui.draw_score(self.screen, self.score)

        elif self.state == STATE_MENU:
            self.ui.draw_menu(self.screen, self.high_score)

        elif self.state == STATE_PAUSED:
            self.ui.draw_score(self.screen, self.score)
            self.ui.draw_pause(self.screen, self.score)

        elif self.state == STATE_DEAD:
            self.ui.draw_death(self.screen, self.score, self.high_score)

        pygame.display.flip()

    # ── Вихід ─────────────────────────────────────────────────────────────────
    @staticmethod
    def _quit():
        pygame.quit()
        sys.exit()
