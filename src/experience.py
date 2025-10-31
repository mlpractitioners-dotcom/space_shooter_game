"""
Experience orb collectible
"""
import pygame
from src.config import *


class ExperienceOrb(pygame.sprite.Sprite):
    """Experience orb dropped by enemies"""
    
    def __init__(self, x, y):
        """
        Initialize an experience orb
        
        Args:
            x: Starting x position
            y: Starting y position
        """
        super().__init__()
        
        self.image = pygame.Surface((XP_ORB_SIZE, XP_ORB_SIZE), pygame.SRCALPHA)
        # Draw a glowing orb
        pygame.draw.circle(
            self.image,
            CYAN,
            (XP_ORB_SIZE // 2, XP_ORB_SIZE // 2),
            XP_ORB_SIZE // 2
        )
        pygame.draw.circle(
            self.image,
            WHITE,
            (XP_ORB_SIZE // 2, XP_ORB_SIZE // 2),
            XP_ORB_SIZE // 4
        )
        
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.centery = y
        
        self.speed = XP_ORB_SPEED
        self.value = XP_VALUE
        
    def update(self):
        """Update orb position"""
        self.rect.y += self.speed
        
        # Remove if off screen
        if self.rect.top > SCREEN_HEIGHT:
            self.kill()



