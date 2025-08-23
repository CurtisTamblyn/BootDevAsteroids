import pygame
import random

from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):

    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        line_width = 2
        asteroid_color = (128,255,255)
        pygame.draw.circle(screen, asteroid_color, (self.position.x, self.position.y), self.radius, line_width)

    def update(self, delta_time):
        forward = self.velocity.rotate(0) * delta_time
        self.position += forward

    def split(self):
        self.kill()
        if(self.radius <= ASTEROID_MIN_RADIUS):
            return
        
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        split_angle = random.uniform(20, 50)

        left_asteroid = Asteroid(self.position.x, self.position.y, new_radius)
        left_asteroid.velocity = self.velocity.rotate(split_angle) * 1.2

        right_asteroid = Asteroid(self.position.x, self.position.y, new_radius)
        right_asteroid.velocity = self.velocity.rotate(-split_angle) * 1.2