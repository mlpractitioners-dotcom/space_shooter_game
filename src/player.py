"""
Player ship class
"""
import pygame
from src.config import *
from src.projectile import Projectile
from src.sprites import PLAYER_PATTERN, draw_pixel_art


class Player(pygame.sprite.Sprite):
    """Player controlled ship"""
    
    def __init__(self):
        """Initialize the player"""
        super().__init__()
        
        # Create player surface (simple triangle shape)
        self.image = pygame.Surface((PLAYER_WIDTH, PLAYER_HEIGHT), pygame.SRCALPHA)
        self.draw_ship()
        self.rect = self.image.get_rect()
        self.rect.centerx = PLAYER_START_X
        self.rect.centery = PLAYER_START_Y
        
        # Movement
        self.speed = PLAYER_SPEED
        self.vel_x = 0
        self.vel_y = 0
        
        # Health
        self.max_health = PLAYER_MAX_HEALTH
        self.health = self.max_health
        
        # Shooting
        self.fire_rate = PLAYER_FIRE_RATE
        self.last_shot = 0
        self.bullet_damage = BULLET_DAMAGE
        self.multi_shot = 1  # Number of bullets to fire
        
        # Experience
        self.xp = 0
        self.level = 1
        
        # Powerup effects
        self.powerups_active = {}
        self.invincible = False
        self.invincible_timer = 0
        
        # Upgrade attributes
        self.xp_collection_range = 1.0
        self.powerup_drop_multiplier = 1.0
        
    def draw_ship(self):
        """Draw the player ship as pixel art"""
        colors = {
            0: None,  # Transparent
            1: BLUE,
            2: CYAN,
        }
        draw_pixel_art(self.image, PLAYER_PATTERN, colors, scale=5)
        
    def update(self):
        """Update player state"""
        # Get keyboard input
        keys = pygame.key.get_pressed()
        
        # Reset velocity
        self.vel_x = 0
        self.vel_y = 0
        
        # Movement (WASD or Arrow keys)
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.vel_x = -self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.vel_x = self.speed
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.vel_y = -self.speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.vel_y = self.speed
            
        # Update position
        self.rect.x += self.vel_x
        self.rect.y += self.vel_y
        
        # Keep player on screen
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > SCREEN_HEIGHT:
            self.rect.bottom = SCREEN_HEIGHT
            
        # Update powerup timers
        self.update_powerups()
        
        # Update invincibility
        if self.invincible:
            self.invincible_timer -= 1
            if self.invincible_timer <= 0:
                self.invincible = False
                
    def update_and_shoot(self):
        """Update player and handle shooting, return bullets created"""
        self.update()
        
        # Shooting
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:
            return self.shoot()
        return None
                
    def shoot(self):
        """Fire projectiles and return list of bullets created"""
        now = pygame.time.get_ticks()
        if now - self.last_shot > self.fire_rate:
            self.last_shot = now
            bullets = []
            
            # Create bullets based on multi_shot level
            if self.multi_shot == 1:
                bullet = Projectile(
                    self.rect.centerx,
                    self.rect.top,
                    0,
                    -BULLET_SPEED,
                    self.bullet_damage,
                    YELLOW,
                    is_player_bullet=True
                )
                bullets.append(bullet)
                
            elif self.multi_shot == 2:
                # Double shot
                for offset in [-10, 10]:
                    bullet = Projectile(
                        self.rect.centerx + offset,
                        self.rect.top,
                        0,
                        -BULLET_SPEED,
                        self.bullet_damage,
                        YELLOW,
                        is_player_bullet=True
                    )
                    bullets.append(bullet)
                    
            elif self.multi_shot >= 3:
                # Triple shot with spread
                for angle_offset in [-0.2, 0, 0.2]:
                    bullet = Projectile(
                        self.rect.centerx,
                        self.rect.top,
                        angle_offset * BULLET_SPEED,
                        -BULLET_SPEED,
                        self.bullet_damage,
                        YELLOW,
                        is_player_bullet=True
                    )
                    bullets.append(bullet)
                    
            return bullets
        return None
                    
    def take_damage(self, damage):
        """Take damage"""
        if not self.invincible:
            self.health -= damage
            if self.health < 0:
                self.health = 0
                
    def add_xp(self, amount):
        """Add experience points"""
        self.xp += amount
        # Level up logic is now handled in game.py to trigger upgrade screen
            
    def apply_powerup(self, powerup_type):
        """Apply a powerup effect"""
        now = pygame.time.get_ticks()
        
        if powerup_type == "fire_rate":
            self.fire_rate = max(50, PLAYER_FIRE_RATE // 2)
            self.powerups_active["fire_rate"] = now + POWERUP_DURATION
            
        elif powerup_type == "multi_shot":
            self.multi_shot = min(self.multi_shot + 1, 3)
            self.powerups_active["multi_shot"] = now + POWERUP_DURATION
            
        elif powerup_type == "shield":
            self.invincible = True
            self.invincible_timer = POWERUP_DURATION // (1000 // FPS)  # Convert to frames
            self.powerups_active["shield"] = now + POWERUP_DURATION
            
        elif powerup_type == "speed":
            self.speed = PLAYER_SPEED * 1.5
            self.powerups_active["speed"] = now + POWERUP_DURATION
            
        elif powerup_type == "damage":
            self.bullet_damage = BULLET_DAMAGE * 2
            self.powerups_active["damage"] = now + POWERUP_DURATION
            
        elif powerup_type == "health":
            self.health = min(self.health + 50, self.max_health)
            
    def update_powerups(self):
        """Update powerup timers and remove expired ones"""
        now = pygame.time.get_ticks()
        expired = []
        
        for powerup_type, end_time in self.powerups_active.items():
            if now >= end_time:
                expired.append(powerup_type)
                
        for powerup_type in expired:
            self.remove_powerup(powerup_type)
            
    def remove_powerup(self, powerup_type):
        """Remove a powerup effect"""
        if powerup_type in self.powerups_active:
            del self.powerups_active[powerup_type]
            
        # Reset to defaults
        if powerup_type == "fire_rate":
            self.fire_rate = PLAYER_FIRE_RATE
        elif powerup_type == "multi_shot":
            self.multi_shot = 1
        elif powerup_type == "speed":
            self.speed = PLAYER_SPEED
        elif powerup_type == "damage":
            self.bullet_damage = BULLET_DAMAGE

