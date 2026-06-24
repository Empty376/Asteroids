import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt) -> None:
        self.position += (self.velocity * dt)
    
    def split(self):
        self.kill()


        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        log_event("asteroid_split")
        
        random_angle = random.uniform(20, 50)     
        
        a = self.velocity.rotate(random_angle)
        b = self.velocity.rotate(-random_angle)
        
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        
        First_Asteroid = Asteroid(self.position.x, self.position.y, new_radius)
        First_Asteroid.velocity = a * 1.2
        Second_Asteroid = Asteroid(self.position.x, self.position.y, new_radius)
        Second_Asteroid.velocity = b * 1.2