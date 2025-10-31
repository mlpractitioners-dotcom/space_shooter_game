"""
User Interface drawing system
"""
import pygame
from src.config import *


class UI:
    """Handles all UI rendering"""
    
    def __init__(self):
        """Initialize UI"""
        self.font = pygame.font.Font(None, UI_FONT_SIZE)
        self.small_font = pygame.font.Font(None, 18)
        
    def draw(self, screen, player, score, level):
        """
        Draw main game UI
        
        Args:
            screen: Pygame surface to draw on
            player: Player object
            score: Current score
            level: Current level
        """
        # Draw health bar
        self.draw_health_bar(screen, player.health, player.max_health, UI_PADDING, UI_PADDING)
        
        # Draw score
        score_text = self.font.render(f"Score: {score}", True, WHITE)
        screen.blit(score_text, (SCREEN_WIDTH // 2 - score_text.get_width() // 2, UI_PADDING))
        
        # Draw level
        level_text = self.font.render(f"Level: {level}", True, YELLOW)
        screen.blit(level_text, (SCREEN_WIDTH - level_text.get_width() - UI_PADDING, UI_PADDING))
        
        # Draw XP bar
        xp_y = UI_PADDING + HEALTH_BAR_HEIGHT + 10
        self.draw_xp_bar(screen, player.xp, player.level, UI_PADDING, xp_y)
        
        # Draw active powerups
        self.draw_active_powerups(screen, player)
        
    def draw_health_bar(self, screen, health, max_health, x, y):
        """Draw health bar"""
        # Background
        pygame.draw.rect(screen, DARK_GRAY, (x, y, HEALTH_BAR_WIDTH, HEALTH_BAR_HEIGHT))
        
        # Health
        health_width = int((health / max_health) * HEALTH_BAR_WIDTH)
        health_color = GREEN if health > 50 else (YELLOW if health > 25 else RED)
        pygame.draw.rect(screen, health_color, (x, y, health_width, HEALTH_BAR_HEIGHT))
        
        # Border
        pygame.draw.rect(screen, WHITE, (x, y, HEALTH_BAR_WIDTH, HEALTH_BAR_HEIGHT), 2)
        
        # Text
        health_text = self.small_font.render(f"HP: {int(health)}/{int(max_health)}", True, WHITE)
        screen.blit(health_text, (x + 5, y + 2))
        
    def draw_xp_bar(self, screen, xp, level, x, y):
        """Draw experience bar"""
        xp_width = 150
        xp_height = 15
        
        # Calculate XP for current level
        xp_for_next_level = level * 100
        current_level_xp = xp % 100
        
        # Background
        pygame.draw.rect(screen, DARK_GRAY, (x, y, xp_width, xp_height))
        
        # XP progress
        xp_progress = int((current_level_xp / 100) * xp_width)
        pygame.draw.rect(screen, CYAN, (x, y, xp_progress, xp_height))
        
        # Border
        pygame.draw.rect(screen, WHITE, (x, y, xp_width, xp_height), 1)
        
        # Text
        xp_text = self.small_font.render(f"XP: {current_level_xp}/100", True, WHITE)
        screen.blit(xp_text, (x + 5, y))
        
    def draw_boss_health(self, screen, boss):
        """Draw boss health bar at top of screen"""
        bar_width = 400
        bar_height = 30
        x = SCREEN_WIDTH // 2 - bar_width // 2
        y = 50
        
        # Background
        pygame.draw.rect(screen, DARK_GRAY, (x, y, bar_width, bar_height))
        
        # Health
        health_width = int((boss.health / boss.max_health) * bar_width)
        pygame.draw.rect(screen, RED, (x, y, health_width, bar_height))
        
        # Border
        pygame.draw.rect(screen, WHITE, (x, y, bar_width, bar_height), 3)
        
        # Text
        boss_text = self.font.render("BOSS", True, WHITE)
        text_rect = boss_text.get_rect(center=(SCREEN_WIDTH // 2, y - 20))
        screen.blit(boss_text, text_rect)
        
        health_text = self.small_font.render(
            f"{int(boss.health)}/{int(boss.max_health)}", 
            True, 
            WHITE
        )
        health_rect = health_text.get_rect(center=(SCREEN_WIDTH // 2, y + bar_height // 2))
        screen.blit(health_text, health_rect)
        
    def draw_active_powerups(self, screen, player):
        """Draw icons for active powerups"""
        x = UI_PADDING
        y = SCREEN_HEIGHT - 40
        
        powerup_icons = {
            "fire_rate": ("F", YELLOW),
            "multi_shot": ("M", ORANGE),
            "shield": ("S", CYAN),
            "speed": ("V", GREEN),
            "damage": ("D", RED)
        }
        
        offset = 0
        for powerup_type, end_time in player.powerups_active.items():
            if powerup_type in powerup_icons:
                symbol, color = powerup_icons[powerup_type]
                
                # Draw icon box
                box_size = 30
                pygame.draw.rect(screen, color, (x + offset, y, box_size, box_size))
                pygame.draw.rect(screen, WHITE, (x + offset, y, box_size, box_size), 2)
                
                # Draw symbol
                text = self.font.render(symbol, True, BLACK)
                text_rect = text.get_rect(center=(x + offset + box_size // 2, y + box_size // 2))
                screen.blit(text, text_rect)
                
                offset += box_size + 5



