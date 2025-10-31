"""
Enemy ship classes
"""
import pygame
import math
import random
from src.config import *
from src.projectile import Projectile
from src.sprites import (
    BASIC_ENEMY_PATTERN,
    WEAVING_ENEMY_PATTERN, 
    SHOOTING_ENEMY_PATTERN,
    draw_pixel_art
)


class Enemy(pygame.sprite.Sprite):
    """Base enemy class"""
    
    def __init__(self, x, y, level=1):
        """
        Initialize an enemy
        
        Args:
            x: Starting x position
            y: Starting y position
            level: Game level (affects difficulty)
        """
        super().__init__()
        
        self.level = level
        self.width = ENEMY_WIDTH
        self.height = ENEMY_HEIGHT
        
        # Create enemy surface
        self.image = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        self.color = RED
        self.draw_enemy()
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        # Movement
        self.speed = ENEMY_SPEED * (1 + (level - 1) * 0.1)
        self.vel_x = 0
        self.vel_y = self.speed
        
        # Health
        self.max_health = int(ENEMY_HEALTH * (1 + (level - 1) * 0.3))
        self.health = self.max_health
        
        # Score value
        self.score_value = 10
        
    def draw_enemy(self):
        """Draw the enemy ship as pixel art"""
        colors = {
            0: None,  # Transparent
            1: self.color,
            2: DARK_RED,
        }
        draw_pixel_art(self.image, BASIC_ENEMY_PATTERN, colors, scale=5)
        
    def update(self):
        """Update enemy position"""
        # Check for special movement patterns
        if hasattr(self, 'is_circle') and self.is_circle:
            # Rotate in circle
            self.circle_angle += 0.02
            self.circle_center_y += 1  # Move circle downward
            self.rect.x = int(self.circle_center_x + math.cos(self.circle_angle) * self.circle_radius)
            self.rect.y = int(self.circle_center_y + math.sin(self.circle_angle) * self.circle_radius)
        elif hasattr(self, 'is_burst') and self.is_burst:
            # Burst pattern movement
            self.rect.x += self.vel_x
            self.rect.y += self.vel_y
        else:
            # Normal movement
            self.rect.x += self.vel_x
            self.rect.y += self.vel_y
        
        # Remove if off screen
        if self.rect.top > SCREEN_HEIGHT or self.rect.right < 0 or self.rect.left > SCREEN_WIDTH:
            self.kill()
            
    def take_damage(self, damage):
        """Take damage"""
        self.health -= damage


class BasicEnemy(Enemy):
    """Basic enemy that moves straight down"""
    
    def __init__(self, x, y, level=1):
        super().__init__(x, y, level)
        self.color = RED
        self.draw_enemy()
        

class WeavingEnemy(Enemy):
    """Enemy that weaves side to side while moving down"""
    
    def __init__(self, x, y, level=1):
        super().__init__(x, y, level)
        self.color = ORANGE
        self.pattern = WEAVING_ENEMY_PATTERN
        self.draw_weaving_enemy()
        
        self.start_x = x
        self.time = 0
        self.amplitude = WEAVING_ENEMY_AMPLITUDE
        self.frequency = WEAVING_ENEMY_FREQUENCY
        self.score_value = 15
        
    def draw_weaving_enemy(self):
        """Draw weaving enemy with different pattern"""
        colors = {
            0: None,
            1: self.color,
            2: YELLOW,
        }
        draw_pixel_art(self.image, self.pattern, colors, scale=5)
        
    def update(self):
        """Update with weaving motion"""
        self.time += 1
        
        # Sine wave movement
        self.rect.x = self.start_x + math.sin(self.time * self.frequency) * self.amplitude
        self.rect.y += self.vel_y
        
        # Remove if off screen
        if self.rect.top > SCREEN_HEIGHT:
            self.kill()


class ShootingEnemy(Enemy):
    """Enemy that can shoot back at the player"""
    
    def __init__(self, x, y, level=1):
        super().__init__(x, y, level)
        self.color = PURPLE
        self.pattern = SHOOTING_ENEMY_PATTERN
        self.draw_shooting_enemy()
        
        self.fire_rate = SHOOTING_ENEMY_FIRE_RATE
        self.last_shot = pygame.time.get_ticks()
        self.score_value = 20
        self.pending_bullets = []
        
    def draw_shooting_enemy(self):
        """Draw shooting enemy with gun pattern"""
        colors = {
            0: None,
            1: self.color,
            2: RED,
        }
        draw_pixel_art(self.image, self.pattern, colors, scale=5)
        
    def update(self):
        """Update and potentially shoot"""
        super().update()
        
        # Clear pending bullets
        self.pending_bullets = []
        
        # Shoot at player occasionally
        now = pygame.time.get_ticks()
        if now - self.last_shot > self.fire_rate and self.rect.y > 0:
            if random.random() < 0.3:  # 30% chance when ready
                bullet = self.shoot()
                if bullet:
                    self.pending_bullets.append(bullet)
                self.last_shot = now
                
    def shoot(self):
        """Fire a projectile downward"""
        bullet = Projectile(
            self.rect.centerx,
            self.rect.bottom,
            0,
            ENEMY_BULLET_SPEED,
            ENEMY_BULLET_DAMAGE,
            PURPLE,
            is_player_bullet=False
        )
        return bullet
        
    def get_bullets(self):
        """Return any bullets created this frame"""
        bullets = self.pending_bullets
        self.pending_bullets = []
        return bullets

