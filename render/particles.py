"""粒子系统"""
import random
import math
import pygame


class Particle:
    def __init__(self, x, y, vx, vy, color, lifetime, size=3):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.color = color
        self.lifetime = lifetime
        self.max_lifetime = lifetime
        self.size = size

    def update(self, dt):
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.lifetime -= dt

    def is_alive(self):
        return self.lifetime > 0

    def draw(self, surface):
        alpha = max(0, self.lifetime / self.max_lifetime)
        r, g, b = self.color
        size = max(1, int(self.size * alpha))
        pygame.draw.circle(surface, (r, g, b), (int(self.x), int(self.y)), size)


class ParticleSystem:
    def __init__(self):
        self._particles: list[Particle] = []

    def emit_hearts(self, x, y, count=6):
        for _ in range(count):
            vx = random.uniform(-30, 30)
            vy = random.uniform(-60, -20)
            self._particles.append(
                Particle(
                    x + random.randint(-10, 10),
                    y,
                    vx,
                    vy,
                    (255, 100, 150),
                    random.uniform(1.0, 2.0),
                    4,
                )
            )

    def emit_stars(self, x, y, count=12):
        for _ in range(count):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(30, 80)
            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed
            self._particles.append(
                Particle(
                    x,
                    y,
                    vx,
                    vy,
                    (255, 255, 100),
                    random.uniform(0.8, 1.5),
                    3,
                )
            )

    def emit_confetti(self, x, y, count=20):
        colors = [
            (255, 100, 100),
            (100, 255, 100),
            (100, 100, 255),
            (255, 255, 100),
            (255, 100, 255),
        ]
        for _ in range(count):
            vx = random.uniform(-50, 50)
            vy = random.uniform(-80, -20)
            color = random.choice(colors)
            self._particles.append(
                Particle(
                    x + random.randint(-20, 20),
                    y,
                    vx,
                    vy,
                    color,
                    random.uniform(1.5, 3.0),
                    4,
                )
            )

    def update(self, dt):
        for p in self._particles:
            p.update(dt)
            p.vy += 50 * dt  # gravity
        self._particles = [p for p in self._particles if p.is_alive()]

    def draw(self, surface):
        for p in self._particles:
            p.draw(surface)

    @property
    def count(self):
        return len(self._particles)
