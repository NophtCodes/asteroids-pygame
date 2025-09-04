import pygame
import random
import math
from circleshape import CircleShape
from constants import *
class Asteroid(CircleShape):
    def __init__(self,x,y,radius):
        super().__init__(x,y,radius)
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius)
    def update(self,dt):
        self.position += self.velocity * dt
    def split(self):
        self.kill()
        random_angle = random.uniform(20, 50)
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        vel1 = self.velocity.rotate(random_angle) * 1.2
        vel2 = self.velocity.rotate(-random_angle) * 1.2

        new_radius = self.radius - ASTEROID_MIN_RADIUS
        
        a1 = Asteroid(self.position.x, self.position.y, new_radius)
        a1.velocity = vel1
        a2 = Asteroid(self.position.x, self.position.y, new_radius)
        a2.velocity = vel2