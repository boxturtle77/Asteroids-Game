import pygame
from constants import *
from player import Player
from logger import log_state
from asteroid import Asteroid
from asteroidfield import AsteroidField
import sys
from logger import log_event
from shot import *


def main():
    pygame.init()
    
    # initialize screen  
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    # start clock
    clock = pygame.time.Clock()
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable, )
    asteroid_field = AsteroidField()
    Shot.containers = (shots, updatable, drawable)

    Player.containers = (updatable, drawable)
       
    # put player in the center of the screen in each frame
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    # start dt variable at 0
    dt = 0
    running = True
    
    
    while running:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        # Update all updatable objects
        for obj in updatable:
            obj.update(dt)
     
     # Update player (move this outside the event loop)
        for asteroid in asteroids:
            if asteroid.collides_with(player):        
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()
                    
      
        
     # Draw and Render (keep this)
        screen.fill("black")
       
        for obj in drawable:
            obj.draw(screen)
                
        player.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000.0    
        #print(dt)
    
print("Starting Asteroids with pygame version: VERSION")
print(f"Screen width: {SCREEN_WIDTH}")
print(f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
