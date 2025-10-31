"""
Projectile/bullet class
"""
import pygame
from src.config import *


class Projectile(pygame.sprite.Sprite):
    """Bullet fired by player or enemies"""
    
    def __init__(self, x, y, vel_x, vel_y, damage, color, is_player_bullet=False):
        """
        Initialize a projectile
        
        Args:
            x: Starting x position
            y: Starting y position
            vel_x: X velocity
            vel_y: Y velocity
            damage: Damage dealt on hit
            color: Color of the bullet
            is_player_bullet: True if fired by player, False if enemy
        """
        super().__init__()
        
        self.image = pygame.Surface((BULLET_WIDTH, BULLET_HEIGHT))
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.centery = y
        
        self.vel_x = vel_x
        self.vel_y = vel_y
        self.damage = damage
        self.is_player_bullet = is_player_bullet
        
    def update(self):
        """Update projectile position"""
        self.rect.x += self.vel_x
        self.rect.y += self.vel_y
        
        # Remove if off screen
        if (self.rect.bottom < 0 or 
            self.rect.top > SCREEN_HEIGHT or
            self.rect.right < 0 or
            self.rect.left > SCREEN_WIDTH):
            self.kill()



