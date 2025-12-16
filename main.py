import pygame
from constants import *
import sys
from logger import  *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
pygame.init()


def main():
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
	print("Starting Asteroids with pygame version: 2.6.1")
	print(f"Screen width: {SCREEN_WIDTH}")
	print(f"Screen height: {SCREEN_HEIGHT}")
	clock = pygame.time.Clock()
	dt = 0
	shots = pygame.sprite.Group()
	asteroids = pygame.sprite.Group()
	updatable = pygame.sprite.Group()
	drawable = pygame.sprite.Group()
	Shot.containers = (shots, updatable, drawable)
	AsteroidField.containers = updatable
	Asteroid.containers = (asteroids, updatable,drawable)
	Player.containers = (updatable, drawable)
	field = AsteroidField()
	ship = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
	while True:
		log_state()	
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				return
		screen.fill("black")
		updatable.update(dt)
		for asteroid in asteroids:
			for shot in shots:
				if asteroid.collides_with(shot):
					log_event("asteroid_shot")
					asteroid.split()
			if ship.collides_with(asteroid):
				log_event("player_hit")
				print("Game Over!")
				sys.exit()
		for ob in drawable:
			ob.draw(screen)
		pygame.display.flip()
		dt = clock.tick(60) / 1000
		# print(dt)
if __name__ == "__main__":
    main()

