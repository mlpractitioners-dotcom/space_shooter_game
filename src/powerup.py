"""
Powerup collectible class
"""
import pygame
import random
from src.config import *


class Powerup(pygame.sprite.Sprite):
    """Powerup dropped by enemies"""
    
    POWERUP_TYPES = {
        "fire_rate": {"color": YELLOW, "symbol": "F"},
        "multi_shot": {"color": ORANGE, "symbol": "M"},
        "shield": {"color": CYAN, "symbol": "S"},
        "speed": {"color": GREEN, "symbol": "V"},
        "damage": {"color": RED, "symbol": "D"},
        "health": {"color": PURPLE, "symbol": "H"}
    }
    
    def __init__(self, x, y, powerup_type=None):
        """
        Initialize a powerup
        
        Args:
            x: Starting x position
            y: Starting y position
            powerup_type: Type of powerup (random if None)
        """
        super().__init__()
        
        # Random powerup type if not specified
        if powerup_type is None:
            self.powerup_type = random.choice(list(self.POWERUP_TYPES.keys()))
        else:
            self.powerup_type = powerup_type
            
        # Get powerup properties
        powerup_data = self.POWERUP_TYPES[self.powerup_type]
        self.color = powerup_data["color"]
        self.symbol = powerup_data["symbol"]
        
        # Create powerup surface
        self.image = pygame.Surface((POWERUP_SIZE, POWERUP_SIZE), pygame.SRCALPHA)
        self.draw_powerup()
        
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.centery = y
        
        self.speed = POWERUP_SPEED
        
    def draw_powerup(self):
        """Draw the powerup icon"""
        # Draw a square with rounded corners effect
        pygame.draw.rect(
            self.image,
            self.color,
            (2, 2, POWERUP_SIZE - 4, POWERUP_SIZE - 4)
        )
        pygame.draw.rect(
            self.image,
            WHITE,
            (2, 2, POWERUP_SIZE - 4, POWERUP_SIZE - 4),
            2
        )
        
        # Draw symbol
        font = pygame.font.Font(None, 20)
        text = font.render(self.symbol, True, BLACK)
        text_rect = text.get_rect(center=(POWERUP_SIZE // 2, POWERUP_SIZE // 2))
        self.image.blit(text, text_rect)
        
    def update(self):
        """Update powerup position"""
        self.rect.y += self.speed
        
        # Remove if off screen
        if self.rect.top > SCREEN_HEIGHT:
            self.kill()



