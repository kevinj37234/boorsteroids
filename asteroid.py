import pygame
from circleshape import CircleShape
from constants import  *

class Player(CircleShape):

	def __init__(self, x, y, radius):
		self.x = x
		self.y = y
		self.radius = radius

	def draw(self, screen):
		points = self.triangle()
        pygame.draw.circle(screen, "white", (self.x,self.y), self.radius, LINE_WIDTH)
	def update(self, dt):
        self.move(self.velocity)
