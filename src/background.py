"""
Scrolling background with stars
"""
import pygame
import random
from src.config import *


class Star:
    """Individual star in the background"""
    
    def __init__(self):
        """Initialize a star at random position"""
        self.x = random.randint(0, SCREEN_WIDTH)
        self.y = random.randint(0, SCREEN_HEIGHT)
        self.speed = random.uniform(0.5, 2.5)
        self.brightness = random.randint(100, 255)
        self.size = random.randint(1, 3)
        
    def update(self):
        """Move star downward"""
        self.y += self.speed
        
        # Wrap around to top
        if self.y > SCREEN_HEIGHT:
            self.y = 0
            self.x = random.randint(0, SCREEN_WIDTH)
            
    def draw(self, screen):
        """Draw the star"""
        color = (self.brightness, self.brightness, self.brightness)
        if self.size == 1:
            screen.set_at((int(self.x), int(self.y)), color)
        else:
            pygame.draw.circle(screen, color, (int(self.x), int(self.y)), self.size)


class Background:
    """Scrolling star field background"""
    
    def __init__(self, num_stars=150):
        """
        Initialize background
        
        Args:
            num_stars: Number of stars in the field
        """
        self.stars = [Star() for _ in range(num_stars)]
        
    def update(self):
        """Update all stars"""
        for star in self.stars:
            star.update()
            
    def draw(self, screen):
        """Draw the background"""
        # Background is already filled black in main game loop
        for star in self.stars:
            star.draw(screen)



