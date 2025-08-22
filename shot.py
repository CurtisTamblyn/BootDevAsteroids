import pygame

from circleshape import CircleShape
from constants import SHOT_RADIUS

class Shot(CircleShape):
    
    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)

    def draw(self, screen):
        line_width = 2
        shot_color = (255,128,255)
        pygame.draw.circle(screen, shot_color, (self.position.x, self.position.y), self.radius, line_width)

    def update(self, delta_time):
        forward = self.velocity.rotate(0) * delta_time
        self.position += forward