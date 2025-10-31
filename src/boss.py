"""
Boss enemy class
"""
import pygame
import random
import math
from src.config import *
from src.projectile import Projectile
from src.sprites import BOSS_PATTERN, draw_pixel_art


class Boss(pygame.sprite.Sprite):
    """Boss enemy with multiple attack patterns"""
    
    def __init__(self, x, y, level=1):
        """
        Initialize the boss
        
        Args:
            x: Starting x position
            y: Starting y position
            level: Game level (affects difficulty)
        """
        super().__init__()
        
        self.level = level
        self.width = BOSS_WIDTH
        self.height = BOSS_HEIGHT
        
        # Create boss surface
        self.image = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        self.color = DARK_RED
        self.draw_boss()
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.centery = y
        
        # Movement
        self.speed = BOSS_SPEED
        self.direction = 1  # 1 for right, -1 for left
        self.move_range = (BOSS_WIDTH, SCREEN_WIDTH - BOSS_WIDTH)
        
        # Health
        self.max_health = int(BOSS_HEALTH * (1 + (level - 1) * 0.5))
        self.health = self.max_health
        
        # Combat
        self.fire_rate = BOSS_FIRE_RATE
        self.last_shot = pygame.time.get_ticks()
        self.attack_pattern = 0
        self.pattern_timer = 0
        self.pending_bullets = []
        
        # Score value
        self.score_value = 500
        
        # Animation
        self.time = 0
        
    def draw_boss(self):
        """Draw the boss ship as pixel art - larger and more imposing"""
        colors = {
            0: None,  # Transparent
            1: self.color,
            2: RED,
            3: ORANGE,
        }
        draw_pixel_art(self.image, BOSS_PATTERN, colors, scale=5)
        
    def update(self):
        """Update boss behavior"""
        self.time += 1
        self.pattern_timer += 1
        
        # Clear pending bullets
        self.pending_bullets = []
        
        # Side-to-side movement
        self.rect.x += self.speed * self.direction
        
        # Bounce at edges
        if self.rect.right >= self.move_range[1] and self.direction > 0:
            self.direction = -1
        elif self.rect.left <= self.move_range[0] and self.direction < 0:
            self.direction = 1
            
        # Change attack pattern periodically
        if self.pattern_timer > 180:  # Every 3 seconds at 60 FPS
            self.attack_pattern = random.randint(0, 2)
            self.pattern_timer = 0
            
        # Shoot based on pattern
        bullets = self.shoot()
        if bullets:
            self.pending_bullets.extend(bullets)
        
    def shoot(self):
        """Fire projectiles based on current attack pattern"""
        now = pygame.time.get_ticks()
        
        if now - self.last_shot > self.fire_rate:
            self.last_shot = now
            
            bullets = []
            
            if self.attack_pattern == 0:
                # Pattern 0: Three bullets downward
                for offset in [-30, 0, 30]:
                    bullet = Projectile(
                        self.rect.centerx + offset,
                        self.rect.bottom,
                        0,
                        ENEMY_BULLET_SPEED,
                        ENEMY_BULLET_DAMAGE * 1.5,
                        RED,
                        is_player_bullet=False
                    )
                    bullets.append(bullet)
                    
            elif self.attack_pattern == 1:
                # Pattern 1: Spread shot (5 bullets in fan)
                for angle in [-0.5, -0.25, 0, 0.25, 0.5]:
                    bullet = Projectile(
                        self.rect.centerx,
                        self.rect.bottom,
                        angle * ENEMY_BULLET_SPEED * 2,
                        ENEMY_BULLET_SPEED,
                        ENEMY_BULLET_DAMAGE,
                        ORANGE,
                        is_player_bullet=False
                    )
                    bullets.append(bullet)
                    
            elif self.attack_pattern == 2:
                # Pattern 2: Spiral/circular bullets
                for i in range(8):
                    angle = (self.time + i * 45) * math.pi / 180
                    bullet = Projectile(
                        self.rect.centerx,
                        self.rect.centery,
                        math.cos(angle) * ENEMY_BULLET_SPEED * 0.7,
                        math.sin(angle) * ENEMY_BULLET_SPEED * 0.7,
                        ENEMY_BULLET_DAMAGE,
                        PURPLE,
                        is_player_bullet=False
                    )
                    bullets.append(bullet)
                    
            return bullets
            
    def take_damage(self, damage):
        """Take damage"""
        self.health -= damage
        
        # Flash effect when hit (could be expanded)
        if self.health > 0:
            # Visual feedback that boss was hit
            pass
            
    def get_bullets(self):
        """Return any bullets created this frame"""
        bullets = self.pending_bullets
        self.pending_bullets = []
        return bullets

