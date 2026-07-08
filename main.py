import pygame
import sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from logger import log_state, log_event

def main():
    pygame.init()
    clock=pygame.time.Clock()
    dt=0.0
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    asteroids, updatable, drawable = pygame.sprite.Group(), pygame.sprite.Group(), pygame.sprite.Group()    
    shots = pygame.sprite.Group()
    AsteroidField.containers = updatable
    Player.containers = updatable, drawable
    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    player=Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    asteroid_field=AsteroidField()
    while (True):
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        updatable.update(dt)
        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()
        screen.fill("black")
        for draw in drawable:
            draw.draw(screen)
        pygame.display.flip()
        dt=clock.tick(60)/1000 #dt measures how long since last frame drawn, in milliseconds, so divide by 1000 for seconds

if __name__ == "__main__":
    main()
