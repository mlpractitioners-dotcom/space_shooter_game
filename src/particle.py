"""
Particle system for visual effects
"""
import pygame
import random
import math
from src.config import *


class Particle:
    """Individual particle"""
    
    def __init__(self, x, y, color):
        """
        Initialize a particle
        
        Args:
            x: Starting x position
            y: Starting y position
            color: Particle color
        """
        self.x = x
        self.y = y
        self.color = color
        
        # Random velocity
        angle = random.uniform(0, 2 * math.pi)
        speed = random.uniform(1, 5)
        self.vel_x = math.cos(angle) * speed
        self.vel_y = math.sin(angle) * speed
        
        # Lifetime
        self.lifetime = random.randint(20, 40)
        self.age = 0
        
        # Size
        self.size = random.randint(2, 5)
        
    def update(self):
        """Update particle"""
        self.x += self.vel_x
        self.y += self.vel_y
        self.vel_y += 0.2  # Gravity
        self.age += 1
        
    def draw(self, screen):
        """Draw particle with fade effect"""
        if self.age < self.lifetime:
            # Fade out
            alpha = 1 - (self.age / self.lifetime)
            fade_color = tuple(int(c * alpha) for c in self.color)
            
            size = max(1, int(self.size * alpha))
            pygame.draw.circle(screen, fade_color, (int(self.x), int(self.y)), size)
            
    def is_alive(self):
        """Check if particle should still exist"""
        return self.age < self.lifetime


class ParticleSystem:
    """Manages all particles"""
    
    def __init__(self):
        """Initialize particle system"""
        self.particles = []
        
    def create_explosion(self, x, y, color, num_particles=20):
        """
        Create an explosion effect
        
        Args:
            x: Explosion center x
            y: Explosion center y
            color: Base color for particles
            num_particles: Number of particles to create
        """
        for _ in range(num_particles):
            # Vary the color slightly
            varied_color = tuple(
                max(0, min(255, c + random.randint(-30, 30))) 
                for c in color
            )
            particle = Particle(x, y, varied_color)
            self.particles.append(particle)
            
    def update(self):
        """Update all particles"""
        for particle in self.particles:
            particle.update()
            
        # Remove dead particles
        self.particles = [p for p in self.particles if p.is_alive()]
        
    def draw(self, screen):
        """Draw all particles"""
        for particle in self.particles:
            particle.draw(screen)



