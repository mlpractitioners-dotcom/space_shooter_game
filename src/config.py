"""
Game configuration and constants
"""

# Display settings
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60
TITLE = "Space Shooter"

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 100, 255)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)
PURPLE = (160, 32, 240)
CYAN = (0, 255, 255)
DARK_RED = (139, 0, 0)
DARK_GRAY = (50, 50, 50)
LIGHT_GRAY = (200, 200, 200)

# Player settings
PLAYER_WIDTH = 40
PLAYER_HEIGHT = 40
PLAYER_SPEED = 5
PLAYER_MAX_HEALTH = 100
PLAYER_FIRE_RATE = 250  # milliseconds between shots
PLAYER_START_X = SCREEN_WIDTH // 2
PLAYER_START_Y = SCREEN_HEIGHT - 100

# Projectile settings
BULLET_WIDTH = 4
BULLET_HEIGHT = 12
BULLET_SPEED = 10
BULLET_DAMAGE = 10
ENEMY_BULLET_SPEED = 5
ENEMY_BULLET_DAMAGE = 10

# Enemy settings
ENEMY_WIDTH = 30
ENEMY_HEIGHT = 30
ENEMY_SPEED = 2
ENEMY_HEALTH = 30
ENEMY_SPAWN_RATE = 1000  # milliseconds
ENEMY_MAX_ON_SCREEN = 25  # Increased for formations

# Weaving enemy settings
WEAVING_ENEMY_AMPLITUDE = 100  # How far they weave side to side
WEAVING_ENEMY_FREQUENCY = 0.02  # How quickly they weave

# Shooting enemy settings
SHOOTING_ENEMY_FIRE_RATE = 2000  # milliseconds

# Boss settings
BOSS_WIDTH = 100
BOSS_HEIGHT = 80
BOSS_SPEED = 3
BOSS_HEALTH = 500
BOSS_FIRE_RATE = 1000
BOSS_TRIGGER_KILLS = 30  # Number of enemies to kill before boss appears

# Powerup settings
POWERUP_SIZE = 25
POWERUP_SPEED = 2
POWERUP_DURATION = 10000  # milliseconds (10 seconds)
POWERUP_DROP_CHANCE = 0.15  # 15% chance

# Experience settings
XP_ORB_SIZE = 10
XP_ORB_SPEED = 3
XP_VALUE = 10
XP_DROP_CHANCE = 0.8  # 80% chance

# Level progression
LEVEL_DIFFICULTY_MULTIPLIER = 1.2  # Each level enemies get 20% harder

# UI settings
UI_FONT_SIZE = 24
UI_PADDING = 10
HEALTH_BAR_WIDTH = 200
HEALTH_BAR_HEIGHT = 20

