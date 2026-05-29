import pygame
import random
from circleshape import CircleShape
from constants import *
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        dest_asteriod_angle = random.uniform(20,50)
        new_asteriod_vel_1 = self.velocity.rotate(dest_asteriod_angle)
        new_asteriod_vel_2 = self.velocity.rotate(-dest_asteriod_angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        asteriod_1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteriod_2 = Asteroid(self.position.x, self.position.y, new_radius)
        asteriod_1.velocity = new_asteriod_vel_1 * 1.2
        asteriod_2.velocity = new_asteriod_vel_2 * 1.2 