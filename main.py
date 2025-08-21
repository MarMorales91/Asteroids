import pygame
import sys
from constants import *
from player import Player
from asteroid import Asteroid
from shot import Shot
from asteroidfield import AsteroidField


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    running = True

    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    bullets = pygame.sprite.Group()


    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (bullets, updatable, drawable)
    AsteroidField.containers = (updatable,)

    player = Player(x, y)
    AsteroidField()


    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill("black")

        for sprite in updatable:
            sprite.update(dt)
        for asteroid in asteroids:
            if asteroid.check_collision(player): 
                print("Game Over")
                sys.exit()
        for asteroid in asteroids:
            for bullet in bullets:
                if asteroid.check_collision(bullet):
                    asteroid.split()
                    bullet.kill()
        for sprite in drawable:
            sprite.draw(screen)

        pygame.display.flip()


        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
