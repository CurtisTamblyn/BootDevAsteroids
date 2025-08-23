import pygame

from constants import *
from player import Player
from asteroid import Asteroid
from shot import Shot
from asteroidfield import AsteroidField

def main():
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    init_passes, init_fails = pygame.init()
    print(f"Init passes: {init_passes}, fails: {init_fails}")

    # Clock and timing parameters
    clock = pygame.time.Clock()
    delta_time = 0
    frame_rate = 60

    # Display initialization
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Key game variables
    game_running = True
    updatables = pygame.sprite.Group()
    drawables = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    bullets = pygame.sprite.Group()

    Player.containers = (updatables, drawables)
    Asteroid.containers = (asteroids, updatables, drawables)
    AsteroidField.containers = (updatables)
    Shot.containers = (bullets, updatables, drawables)

    player = Player(SCREEN_WIDTH//2, SCREEN_HEIGHT//2)
    asteroid_field = AsteroidField()

    while(game_running):
        # Handle update events
        for event in pygame.event.get():
            if(event.type == pygame.QUIT):
                game_running = False

        delta_time = clock.tick(frame_rate)
        delta_time /= 1000

        updatables.update(delta_time)

        # Check shot-asteroid collisions
        for asteroid in asteroids:
            for bullet in bullets:
                if(bullet.collides_with(asteroid)):
                    bullet.kill()
                    asteroid.split()

        # Check player-asteroid collision
        for asteroid in asteroids:
            if(player.collides_with(asteroid)):
                print("Oh no!")
                game_running = False

        screen.fill((0, 0, 0))
        for drawable in drawables:
            drawable.draw(screen)

        # Loop update
        if(game_running):
            pygame.display.flip()

    # Finally, quit our game once we're out of the game loop
    pygame.quit()


if __name__ == "__main__":
    main()
