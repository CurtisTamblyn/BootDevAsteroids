import pygame

from constants import *

def main():
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    init_passes, init_fails = pygame.init()
    print(f"Init passes: {init_passes}, fails: {init_fails}")

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    game_running = True

    while(True):
        # Handle update events
        for event in pygame.event.get():
            if(event.type == pygame.QUIT):
                game_running = False

        screen.fill((0, 0, 0))
        if(game_running):
            pygame.display.flip()

    # Finally, quit our game
    pygame.quit()


if __name__ == "__main__":
    main()
