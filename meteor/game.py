"""游戏循环：更新、碰撞、画。"""

from __future__ import annotations

import random
import sys

import pygame

from . import config as cfg
from .entities import Meteor, Player, Star
from .physics import circles_hit, star_value

# 固定种子的背景星点，避免每帧重算导致闪烁
_BACKGROUND = [
    (random.Random(i).randint(0, cfg.WIDTH),
     random.Random(i + 10_000).randint(0, cfg.HEIGHT),
     random.Random(i).random() * 1.5,
     random.Random(i + 20_000).randint(100, 220))
    for i in range(100)
]


class Game:
    def __init__(self) -> None:
        self.player = Player()
        self.meteors = [Meteor() for _ in range(cfg.METEOR_COUNT)]
        self.stars = [Star() for _ in range(cfg.STAR_COUNT)]
        self.score = 0
        self.stars_collected = 0
        self.game_over = False
        self.star_spawn_timer = 0
        self.font = pygame.font.SysFont(None, 36)
        self.small_font = pygame.font.SysFont(None, 24)

    def reset(self) -> None:
        self.__init__()

    def handle_events(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if self.game_over and event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                self.reset()
        if not self.game_over:
            self.player.move(pygame.key.get_pressed())

    def update(self) -> None:
        if self.game_over:
            return

        for meteor in self.meteors:
            meteor.move()
            if circles_hit(meteor.x, meteor.y, meteor.size, self.player.x, self.player.y, self.player.radius):
                self.player.alive = False
                self.game_over = True
                return

        for star in self.stars:
            star.update()
            if circles_hit(star.x, star.y, star.size, self.player.x, self.player.y, self.player.radius):
                self.score += star_value(star.size, cfg.STAR_BASE_VALUE)
                self.stars_collected += 1
                star.reset()

        self.star_spawn_timer += 1
        if self.star_spawn_timer >= cfg.STAR_SPAWN_FRAMES:
            self.star_spawn_timer = 0
            if random.random() < cfg.STAR_SPAWN_CHANCE and len(self.stars) < cfg.STAR_MAX:
                self.stars.append(Star())

    def draw(self, surface: pygame.Surface) -> None:
        surface.fill(cfg.BG_COLOR)
        for x, y, size, brightness in _BACKGROUND:
            pygame.draw.circle(surface, (brightness, brightness, brightness), (x, y), size or 0.5)

        for star in self.stars:
            star.draw(surface)
        for meteor in self.meteors:
            meteor.draw(surface)
        self.player.draw(surface)

        surface.blit(self.font.render(f"SCORE: {self.score}", True, cfg.TEXT_COLOR), (20, 20))
        surface.blit(self.font.render(f"STAR: {self.stars_collected}", True, cfg.TEXT_COLOR), (20, 60))

        if self.game_over:
            overlay = pygame.Surface((cfg.WIDTH, cfg.HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 180))
            surface.blit(overlay, (0, 0))
            game_over = self.font.render("GAME OVER", True, cfg.DANGER_COLOR)
            final = self.font.render(f"FINAL SCORE: {self.score}", True, cfg.TEXT_COLOR)
            restart = self.font.render("SPACE TO RESTART", True, cfg.RESTART_COLOR)
            surface.blit(game_over, (cfg.WIDTH // 2 - game_over.get_width() // 2, cfg.HEIGHT // 2 - 60))
            surface.blit(final, (cfg.WIDTH // 2 - final.get_width() // 2, cfg.HEIGHT // 2))
            surface.blit(restart, (cfg.WIDTH // 2 - restart.get_width() // 2, cfg.HEIGHT // 2 + 60))


def run() -> None:
    pygame.init()
    surface = pygame.display.set_mode((cfg.WIDTH, cfg.HEIGHT))
    pygame.display.set_caption(cfg.CAPTION)
    clock = pygame.time.Clock()
    game = Game()

    while True:
        game.handle_events()
        game.update()
        game.draw(surface)
        pygame.display.flip()
        clock.tick(cfg.FPS)
