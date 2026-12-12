"""玩家、陨石、星星。位置与速度是纯数据，画由 draw(surface) 负责。"""

from __future__ import annotations

import math
import random

import pygame

from . import config as cfg
from .physics import clamp


class Player:
    def __init__(self) -> None:
        self.x = cfg.WIDTH // 2
        self.y = cfg.HEIGHT - 50
        self.radius = cfg.PLAYER_RADIUS
        self.speed = cfg.PLAYER_SPEED
        self.alive = True
        self.direction = [0, 0]

    def move(self, pressed) -> None:
        """pressed: pygame.key.get_pressed() 的返回值。"""
        self.direction = [0, 0]
        if pressed[pygame.K_LEFT]:
            self.x = clamp(self.x - self.speed, self.radius, cfg.WIDTH - self.radius)
            self.direction[0] = 1
        if pressed[pygame.K_RIGHT]:
            self.x = clamp(self.x + self.speed, self.radius, cfg.WIDTH - self.radius)
            self.direction[0] = -1
        if pressed[pygame.K_UP]:
            self.y = clamp(self.y - self.speed, self.radius, cfg.HEIGHT - self.radius)
            self.direction[1] = 1
        if pressed[pygame.K_DOWN]:
            self.y = clamp(self.y + self.speed, self.radius, cfg.HEIGHT - self.radius)
            self.direction[1] = -1

    def draw(self, surface: pygame.Surface) -> None:
        pygame.draw.circle(surface, cfg.PLAYER_COLOR, (int(self.x), int(self.y)), self.radius)
        pygame.draw.circle(surface, cfg.PLAYER_GLOW,
                           (int(self.x - 4), int(self.y - 4)), self.radius // 3)
        if self.direction != [0, 0]:
            dx, dy = self.direction
            tail = 15
            pygame.draw.polygon(surface, cfg.PLAYER_TAIL, [
                (self.x - dx * tail * 0.7, self.y - dy * tail * 0.7),
                (self.x - dx * tail - dy * 5, self.y - dy * tail + dx * 5),
                (self.x - dx * tail + dy * 5, self.y - dy * tail - dx * 5),
            ])


class Meteor:
    def __init__(self) -> None:
        self.trail = []
        self.reset()

    def reset(self) -> None:
        self.x = random.randint(50, cfg.WIDTH - 50)
        self.y = random.randint(-300, -20)
        self.speed = random.uniform(2.0, 6.0)
        self.size = random.randint(10, 35)
        self.rotation = 0.0
        self.rotation_speed = random.uniform(-3, 3)

    def move(self) -> None:
        self.y += self.speed
        self.rotation += self.rotation_speed
        self.trail.append((self.x, self.y))
        if len(self.trail) > cfg.STAR_TRAIL_LENGTH:
            self.trail.pop(0)
        if self.y > cfg.HEIGHT + 50:
            self.reset()
            self.trail.clear()

    def draw(self, surface: pygame.Surface) -> None:
        for i, (x, y) in enumerate(self.trail):
            ratio = i / max(len(self.trail), 1)
            alpha = ratio * 155 + 100
            radius = int(self.size * (ratio * 0.5 + 0.5))
            if radius <= 0:
                continue
            glow = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
            pygame.draw.circle(glow, (*cfg.METEOR_TRAIL, int(alpha)), (radius, radius), radius)
            surface.blit(glow, (x - radius, y - radius))

        pygame.draw.circle(surface, cfg.METEOR_COLOR, (int(self.x), int(self.y)), self.size)

        points = []
        for i in range(8):
            angle = self.rotation + i * math.pi * 0.25
            offset = random.uniform(0.7, 1.0) * self.size
            points.append((self.x + math.cos(angle) * offset, self.y + math.sin(angle) * offset))
        pygame.draw.polygon(surface, cfg.METEOR_TEXTURE, points)
        pygame.draw.circle(surface, cfg.METEOR_HIGHLIGHT,
                           (int(self.x - self.size * 0.3), int(self.y - self.size * 0.3)),
                           max(1, int(self.size * 0.3)))


class Star:
    def __init__(self) -> None:
        self.pulse_value = 0.0
        self.pulse_speed = 0.05
        self.glow_factor = 1.0
        self.reset()

    def reset(self) -> None:
        self.x = random.randint(30, cfg.WIDTH - 30)
        self.y = random.randint(50, cfg.HEIGHT - 50)
        self.size = random.randint(6, 15)
        self.glow_factor = 0.0

    def update(self) -> None:
        self.pulse_value = (self.pulse_value + self.pulse_speed) % (math.pi * 2)
        if random.random() < 0.05:
            self.glow_factor = random.uniform(1.2, 1.8)
        else:
            self.glow_factor = max(0.8, self.glow_factor * 0.95)

    def draw(self, surface: pygame.Surface) -> None:
        for alpha in range(10, 60, 10):
            radius = int(self.size * 1.2 * (alpha / 60))
            if radius <= 0:
                continue
            glow = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
            pygame.draw.circle(glow, (255, 255, 210, alpha), (radius, radius), radius)
            surface.blit(glow, (self.x - radius, self.y - radius))

        current = self.size * (0.9 + 0.1 * math.sin(self.pulse_value))
        pygame.draw.circle(surface, cfg.STAR_COLOR, (int(self.x), int(self.y)), int(current))
        for angle in range(0, 360, 45):
            rad = math.radians(angle + self.pulse_value * 10)
            dx = math.cos(rad) * current * 0.5
            dy = math.sin(rad) * current * 0.5
            pygame.draw.line(surface, cfg.STAR_COLOR,
                             (self.x - dx, self.y - dy), (self.x + dx, self.y + dy), 2)
