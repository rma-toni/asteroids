import pygame
import sys
from constants import *
from logger import log_state
from logger import log_event
import player
import asteroid
import asteroidfield
import shoot

def main():
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    dt = 0.0

    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shoots = pygame.sprite.Group()

    player.Player.containers = (updatable, drawable)
    asteroid.Asteroid.containers = (asteroids, updatable, drawable)
    asteroidfield.AsteroidField.containers = (updatable)
    shoot.Shoot.containers = (shoots, updatable, drawable)

    af = asteroidfield.AsteroidField()
    user = player.Player(x,y)

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        
        for object in drawable:
            object.draw(screen)
        updatable.update(dt)

        for ast in asteroids:
            if ast.collides_with(user):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for s in shoots:
                if s.collides_with(ast):
                    log_event("asteroid_shot")
                    s.kill()
                    ast.split()
        pygame.display.flip()
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
