import pygame

from circleshape import CircleShape
from shot import Shot
from constants import PLAYER_RADIUS, PLAYER_TURN_SPEED, PLAYER_SPEED, PLAYER_SHOT_SPEED, PLAYER_SHOT_COOLDOWN


class Player(CircleShape):

    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.shot_cooldown = 0.0

    # Create the three vertices of the player triangle
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self, screen):
        line_width = 2
        player_color = (128,255,255)
        pygame.draw.polygon(screen, player_color, self.triangle(), line_width)

    def shoot(self):
        shot_velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOT_SPEED
        shot_position = pygame.Vector2(self.position.x, self.position.y)
        shot = Shot(shot_position.x, shot_position.y)
        shot.velocity = shot_velocity

    def rotate(self, delta_time):
        self.rotation += PLAYER_TURN_SPEED * delta_time 

    def move(self, delta_time):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        forward *= PLAYER_SPEED * delta_time
        self.position += forward

    def update(self, delta_time):
        # Update the shot cooldown
        if(self.shot_cooldown <= 0):
            self.shot_cooldown = 0
        else:
            self.shot_cooldown -= delta_time

        keys = pygame.key.get_pressed()
        if(keys[pygame.K_a]):
            self.rotate(-delta_time)
            
        if(keys[pygame.K_d]):
            self.rotate(delta_time)

        if(keys[pygame.K_w]):
            self.move(delta_time)
        
        if(keys[pygame.K_s]):
            self.move(-delta_time)

        if(keys[pygame.K_SPACE]):
            if(self.shot_cooldown <= 0):
                self.shoot()
                self.shot_cooldown = PLAYER_SHOT_COOLDOWN