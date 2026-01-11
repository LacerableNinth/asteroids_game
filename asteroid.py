import pygame, random
from circleshape import CircleShape
from constants import *
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen, color = "white"):
        pygame.draw.circle(screen, color, self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()

        if ASTEROID_MIN_RADIUS >= self.radius:
            return

        log_event("asteroid_split")
        random_angle = random.uniform(20,50)
        a = self.velocity.rotate(random_angle)
        b = self.velocity.rotate(-random_angle)

        radius = self.radius - ASTEROID_MIN_RADIUS

        asteroid1 = Asteroid(self.position.x, self.position.y, radius)
        asteroid2 = Asteroid(self.position.x, self.position.y, radius)
        asteroid1.velocity = a * 1.2
        asteroid2.velocity = b * 1.2


