import pygame
import sys
from constants import *
from asteroid import Asteroid
from asteroidfield import AsteroidField
from player import Player
from shot import Shot
def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)
 
    asteroid_field = AsteroidField()
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    dt = 0
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
        screen.fill('black')
        updatable.update(dt)
        for obj in drawable:
            obj.draw(screen)
        for a in asteroids:
            if a.check_for_collisions(player):
                print("Game over!")
                sys.exit(1)
            for bullet in shots:
                if a.check_for_collisions(bullet):
                    a.split()
                    bullet.kill()
        pygame.display.flip()
        dt = clock.tick(60) / 1000 
        
    pygame.quit()


if __name__ == "__main__":
    main()
