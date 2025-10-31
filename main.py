"""
Space Shooter Game - Main Entry Point
"""
import pygame
import sys
from src.game import Game


def main():
    """Main entry point for the game"""
    pygame.init()
    
    # Create and run the game
    game = Game()
    game.run()
    
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()



