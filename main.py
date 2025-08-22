import pygame

from constants import *
from player import Player

def main():
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    init_passes, init_fails = pygame.init()
    print(f"Init passes: {init_passes}, fails: {init_fails}")

    # Clock and timing parameters
    clock = pygame.time.Clock()
    deltaTime = 0
    frame_rate = 60

    # Display initialization
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    game_running = True
    player = Player(SCREEN_WIDTH//2, SCREEN_HEIGHT//2)

    while(game_running):
        # Handle update events
        for event in pygame.event.get():
            if(event.type == pygame.QUIT):
                game_running = False

        screen.fill((0, 0, 0))
        player.draw(screen)

        # Loop update
        if(game_running):
            deltaTime = clock.tick(frame_rate)
            deltaTime /= 1000
            pygame.display.flip()

    # Finally, quit our game once we're out of the game loop
    pygame.quit()


if __name__ == "__main__":
    main()
