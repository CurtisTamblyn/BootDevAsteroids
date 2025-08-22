import pygame

from circleshape import CircleShape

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