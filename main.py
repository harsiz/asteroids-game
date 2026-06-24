import pygame
import constants
from logger import log_state
from player import Player


def main():
    pygame.init()
    screen = pygame.display.set_mode(
        (constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT)
    )
    myP = Player(
        x=(constants.SCREEN_WIDTH / 2),
        y=(constants.SCREEN_HEIGHT / 2),
        radius=constants.PLAYER_RADIUS
    )
    clock = pygame.time.Clock()

    dt = 0.0
    while True:
        log_state()

        

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        myP.draw(screen)
        myP.update(dt)



        pygame.display.flip()
        dt = clock.tick(constants.FRAME_RATE) / 1000
        print(dt)
    
    

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {constants.SCREEN_WIDTH}")
    print(f"Screen height: {constants.SCREEN_HEIGHT}")

if __name__ == "__main__":
    main()
