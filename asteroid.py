import pygame
import random
from logger import  *

from circleshape import CircleShape
from constants import  *

class Asteroid(CircleShape):
	def __init__(self, x, y, radius):
		super().__init__(x,y,radius)

	def draw(self, screen):
		pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
	def update(self, dt):
		self.position += (self.velocity * dt)
	def split(self):
		self.kill()
		if self.radius <= ASTEROID_MIN_RADIUS:
			return
		else:
			log_event("asteroid_split")
			newangle = random.uniform(20,50)
			newvelocity = self.velocity.rotate(newangle)
			twovelocity = self.velocity.rotate(newangle * -1)
			newradius = self.radius - ASTEROID_MIN_RADIUS
			newone = Asteroid(self.position.x, self.position.y, newradius)
			newtwo = Asteroid(self.position.x, self.position.y, newradius)
			newone.velocity = newvelocity * 1.2
			newtwo.velocity = twovelocity * 1.2
