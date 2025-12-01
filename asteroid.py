import circleshape
import pygame
from constants import *
from logger import log_event
import random

class Asteroid(circleshape.CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position , self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position=self.position+(self.velocity * dt)
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        v1 = self.velocity.rotate(random.uniform(20,50))
        v2 = self.velocity.rotate(random.uniform(20,50)*-1)
        nradius = self.radius - ASTEROID_MIN_RADIUS
        na1 = Asteroid(self.position.x, self.position.y , nradius)
        na1.velocity = v1*1.2
        na2 = Asteroid(self.position.x, self.position.y , nradius)
        na2.velocity = v2*1.2
        