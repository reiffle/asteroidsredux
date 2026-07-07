import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from player import Player
from logger import log_state

def main():
    pygame.init()
    clock=pygame.time.Clock()
    dt=0.0
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    updatable, drawable = pygame.sprite.Group(), pygame.sprite.Group()    
    Player.containers = updatable, drawable
    player=Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    while (True):
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        updatable.update(dt)
        screen.fill("black")
        for draw in drawable:
            draw.draw(screen)
        pygame.display.flip()
        dt=clock.tick(60)/1000 #dt measures how long since last frame drawn, in milliseconds, so divide by 1000 for seconds

if __name__ == "__main__":
    main()
