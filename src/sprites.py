"""
Pixel art sprite patterns for ships
"""
import pygame

# Player ship - 8x8 pattern
PLAYER_PATTERN = [
    [0,0,0,1,1,0,0,0],
    [0,0,1,1,1,1,0,0],
    [0,0,1,2,2,1,0,0],
    [0,1,1,2,2,1,1,0],
    [1,1,1,1,1,1,1,1],
    [0,1,1,1,1,1,1,0],
    [0,0,1,0,0,1,0,0],
    [0,0,1,0,0,1,0,0],
]

# Basic enemy - 6x6 pattern
BASIC_ENEMY_PATTERN = [
    [0,0,1,1,0,0],
    [0,1,1,1,1,0],
    [1,1,2,2,1,1],
    [1,1,1,1,1,1],
    [0,1,0,0,1,0],
    [1,0,0,0,0,1],
]

# Weaving enemy - 6x6 pattern (more wings)
WEAVING_ENEMY_PATTERN = [
    [0,0,1,1,0,0],
    [0,1,2,2,1,0],
    [1,1,1,1,1,1],
    [1,1,2,2,1,1],
    [1,1,0,0,1,1],
    [1,0,0,0,0,1],
]

# Shooting enemy - 6x6 pattern (with guns)
SHOOTING_ENEMY_PATTERN = [
    [0,1,1,1,1,0],
    [1,1,2,2,1,1],
    [1,2,1,1,2,1],
    [1,1,1,1,1,1],
    [1,0,1,1,0,1],
    [1,0,0,0,0,1],
]

# Boss - 20x16 pattern (larger)
BOSS_PATTERN = [
    [0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,1,1,2,2,2,2,1,1,0,0,0,0,0,0,0],
    [0,0,0,0,1,1,2,2,2,2,2,2,1,1,0,0,0,0,0,0],
    [0,0,0,1,1,1,1,2,3,3,2,1,1,1,1,0,0,0,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [1,1,1,1,2,1,1,1,3,3,1,1,1,2,1,1,1,1,0,0],
    [1,1,1,1,2,2,1,1,1,1,1,1,2,2,1,1,1,1,0,0],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,1,1,0,1,1,0,0,1,1,0,1,1,0,0,0,0,0],
    [0,0,0,1,0,0,1,0,0,0,0,1,0,0,1,0,0,0,0,0],
    [0,0,1,0,0,0,1,0,0,0,0,1,0,0,0,1,0,0,0,0],
    [0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0],
]


def draw_pixel_art(surface, pattern, colors, scale=5):
    """
    Draw a pixel art pattern onto a surface
    
    Args:
        surface: Pygame surface to draw on
        pattern: 2D array of pixel values
        colors: Dictionary mapping pixel values to colors (0 is transparent)
        scale: Size of each pixel
    """
    for y, row in enumerate(pattern):
        for x, pixel in enumerate(row):
            if pixel != 0:
                rect = pygame.Rect(x * scale, y * scale, scale, scale)
                pygame.draw.rect(surface, colors[pixel], rect)

