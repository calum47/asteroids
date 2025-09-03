import pygame
import random
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        # cache current state before killing
        x, y = self.position.x, self.position.y
        r = self.radius
        v = self.velocity

        # remove this asteroid
        self.kill()

        # small asteroids just disappear
        if r <= ASTEROID_MIN_RADIUS:
            return

        # pick a random split angle between 20 and 50 degrees (opposite directions)
        angle = random.uniform(20, 50)
        v1 = v.rotate(angle) * 1.2
        v2 = v.rotate(-angle) * 1.2

        # new (smaller) radius
        new_r = r - ASTEROID_MIN_RADIUS

        # spawn the two new asteroids at the same position
        a1 = Asteroid(x, y, new_r)
        a2 = Asteroid(x, y, new_r)
        a1.velocity = v1
        a2.velocity = v2
