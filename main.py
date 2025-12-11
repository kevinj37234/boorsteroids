import pygame
from constants import *
from logger import log_state
from player import Player
from asteroids import Asteroid
pygame.init()


def main():
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
	print("Starting Asteroids with pygame version: 2.6.1")
	print(f"Screen width: {SCREEN_WIDTH}")
	print(f"Screen height: {SCREEN_HEIGHT}")
	clock = pygame.time.Clock()
	dt = 0
	asteroids = pygame.sprite.Group()
	updatable = pygame.sprite.Group()
	drawable = pygame.sprite.Group()
	Asteroids.contaners = (asteroids, updateable,drawable)
	Player.containers = (updatable, drawable)
	ship = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
	while True:
		log_state()	
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				return
		screen.fill("black")
		updatable.update(dt)
		for ob in drawable:
			ob.draw(screen)
		pygame.display.flip()
		dt = clock.tick(60) / 1000
		# print(dt)
if __name__ == "__main__":
    main()

