"""
Main game controller
"""
import pygame
import random
from src.config import *
from src.player import Player
from src.enemy import BasicEnemy, WeavingEnemy, ShootingEnemy
from src.boss import Boss
from src.powerup import Powerup
from src.experience import ExperienceOrb
from src.ui import UI
from src.background import Background
from src.particle import ParticleSystem
from src.upgrades import UpgradeManager
from src.formations import FormationSpawner


class GameState:
    """Enum for game states"""
    MENU = 0
    PLAYING = 1
    PAUSED = 2
    GAME_OVER = 3
    LEVEL_COMPLETE = 4
    LEVEL_UP = 5


class Game:
    """Main game class managing all game logic"""
    
    def __init__(self):
        """Initialize the game"""
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()
        self.running = True
        self.state = GameState.MENU
        
        # Font for text rendering
        self.font = pygame.font.Font(None, UI_FONT_SIZE)
        self.big_font = pygame.font.Font(None, 48)
        
        # Game variables
        self.level = 1
        self.score = 0
        self.enemy_kill_count = 0
        self.boss_active = False
        
        # Sprite groups
        self.all_sprites = pygame.sprite.Group()
        self.player_group = pygame.sprite.GroupSingle()
        self.enemies = pygame.sprite.Group()
        self.player_bullets = pygame.sprite.Group()
        self.enemy_bullets = pygame.sprite.Group()
        self.powerups = pygame.sprite.Group()
        self.xp_orbs = pygame.sprite.Group()
        
        # Game systems
        self.background = Background()
        self.ui = UI()
        self.particle_system = ParticleSystem()
        
        # Timers
        self.last_enemy_spawn = 0
        self.last_formation_spawn = 0
        self.spawn_mode = "formation"  # "formation" or "individual"
        
        # Initialize player
        self.player = None
        self.boss = None
        
        # Upgrade system
        self.available_upgrades = []
        self.selected_upgrade_index = 0
        
    def new_game(self):
        """Start a new game"""
        # Clear all sprites
        self.all_sprites.empty()
        self.enemies.empty()
        self.player_bullets.empty()
        self.enemy_bullets.empty()
        self.powerups.empty()
        self.xp_orbs.empty()
        
        # Reset game variables
        self.level = 1
        self.score = 0
        self.enemy_kill_count = 0
        self.boss_active = False
        self.boss = None
        
        # Create player
        self.player = Player()
        self.player_group.add(self.player)
        self.all_sprites.add(self.player)
        
        # Reset timers
        self.last_enemy_spawn = pygame.time.get_ticks()
        
        self.state = GameState.PLAYING
        
    def run(self):
        """Main game loop"""
        while self.running:
            self.clock.tick(FPS)
            self.handle_events()
            self.update()
            self.draw()
            
    def handle_events(self):
        """Handle input events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                
            if event.type == pygame.KEYDOWN:
                if self.state == GameState.MENU:
                    if event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                        self.new_game()
                    elif event.key == pygame.K_ESCAPE:
                        self.running = False
                        
                elif self.state == GameState.PLAYING:
                    if event.key == pygame.K_ESCAPE or event.key == pygame.K_p:
                        self.state = GameState.PAUSED
                        
                elif self.state == GameState.PAUSED:
                    if event.key == pygame.K_ESCAPE or event.key == pygame.K_p:
                        self.state = GameState.PLAYING
                        
                elif self.state == GameState.GAME_OVER:
                    if event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                        self.new_game()
                    elif event.key == pygame.K_ESCAPE:
                        self.state = GameState.MENU
                        
                elif self.state == GameState.LEVEL_COMPLETE:
                    if event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                        self.next_level()
                        
                elif self.state == GameState.LEVEL_UP:
                    if event.key == pygame.K_LEFT or event.key == pygame.K_a:
                        self.selected_upgrade_index = (self.selected_upgrade_index - 1) % len(self.available_upgrades)
                    elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                        self.selected_upgrade_index = (self.selected_upgrade_index + 1) % len(self.available_upgrades)
                    elif event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                        self.apply_selected_upgrade()
                        
    def check_player_level_up(self):
        """Check if player has leveled up"""
        if self.player:
            new_level = 1 + (self.player.xp // 100)
            if new_level > self.player.level:
                self.player.level = new_level
                # Trigger level up screen
                self.available_upgrades = UpgradeManager.get_random_upgrades(3)
                self.selected_upgrade_index = 0
                self.state = GameState.LEVEL_UP
                return True
        return False
    
    def apply_selected_upgrade(self):
        """Apply the selected upgrade and return to playing"""
        if self.available_upgrades and self.player:
            upgrade = self.available_upgrades[self.selected_upgrade_index]
            UpgradeManager.apply_upgrade(self.player, upgrade)
            self.state = GameState.PLAYING
    
    def update(self):
        """Update game state"""
        if self.state == GameState.PLAYING:
            # Check for level up
            self.check_player_level_up()
            # Update background
            self.background.update()
            
            # Let player shoot and collect bullets
            if self.player and self.player.alive():
                bullets = self.player.update_and_shoot()
                if bullets:
                    for bullet in bullets:
                        self.player_bullets.add(bullet)
                        self.all_sprites.add(bullet)
            
            # Update all sprites (except player which we already updated)
            for sprite in self.all_sprites:
                if sprite != self.player:
                    sprite.update()
            
            # Update particles
            self.particle_system.update()
            
            # Handle enemy shooting
            for enemy in self.enemies:
                if hasattr(enemy, 'shoot'):
                    # Check if enemy shot this frame
                    bullets = enemy.get_bullets()
                    if bullets:
                        for bullet in bullets:
                            self.enemy_bullets.add(bullet)
                            self.all_sprites.add(bullet)
            
            # Spawn enemies if boss not active
            if not self.boss_active:
                self.spawn_enemies()
            
            # Check if boss should spawn
            if not self.boss_active and self.enemy_kill_count >= BOSS_TRIGGER_KILLS:
                self.spawn_boss()
            
            # Handle collisions
            self.check_collisions()
            
            # Check win/loss conditions
            if self.player.health <= 0:
                self.state = GameState.GAME_OVER
                
            if self.boss_active and self.boss and self.boss.health <= 0:
                self.boss_active = False
                self.state = GameState.LEVEL_COMPLETE
                
    def spawn_enemies(self):
        """Spawn enemy ships in formations and patterns"""
        now = pygame.time.get_ticks()
        
        # Adjust spawn rate based on level
        formation_spawn_rate = 3000 - (self.level * 100)  # Faster formations at higher levels
        formation_spawn_rate = max(1500, formation_spawn_rate)  # Minimum 1.5 seconds
        
        # Spawn formations periodically
        if now - self.last_formation_spawn > formation_spawn_rate:
            self.last_formation_spawn = now
            
            # 70% chance to spawn formation, 30% chance to spawn individuals
            if random.random() < 0.7:
                # Spawn a formation
                formation_enemies = FormationSpawner.spawn_random_formation(self.level)
                for enemy in formation_enemies:
                    self.enemies.add(enemy)
                    self.all_sprites.add(enemy)
            else:
                # Spawn 2-3 individual enemies with random spacing
                for _ in range(random.randint(2, 3)):
                    enemy_type = random.choices(
                        [BasicEnemy, WeavingEnemy, ShootingEnemy],
                        weights=[0.4, 0.3, 0.3],
                        k=1
                    )[0]
                    
                    x = random.randint(ENEMY_WIDTH, SCREEN_WIDTH - ENEMY_WIDTH)
                    enemy = enemy_type(x, -ENEMY_HEIGHT, self.level)
                    
                    self.enemies.add(enemy)
                    self.all_sprites.add(enemy)
            
    def spawn_boss(self):
        """Spawn the level boss"""
        self.boss_active = True
        
        # Clear remaining enemies
        for enemy in self.enemies:
            enemy.kill()
        
        # Create boss
        self.boss = Boss(SCREEN_WIDTH // 2, 100, self.level)
        self.enemies.add(self.boss)
        self.all_sprites.add(self.boss)
        
    def check_collisions(self):
        """Check all collision interactions"""
        # Player bullets hit enemies
        for bullet in self.player_bullets:
            hit_enemies = pygame.sprite.spritecollide(bullet, self.enemies, False)
            if hit_enemies:
                bullet.kill()
                for enemy in hit_enemies:
                    enemy.take_damage(bullet.damage)
                    if enemy.health <= 0:
                        self.enemy_killed(enemy)
                        
        # Enemy bullets hit player
        if self.player and self.player.alive():
            hits = pygame.sprite.spritecollide(self.player, self.enemy_bullets, True)
            for bullet in hits:
                if not self.player.invincible:
                    self.player.take_damage(bullet.damage)
                    
        # Enemies collide with player
        if self.player and self.player.alive():
            hits = pygame.sprite.spritecollide(self.player, self.enemies, False)
            for enemy in hits:
                if not self.player.invincible:
                    self.player.take_damage(20)
                    enemy.take_damage(enemy.health)  # Kill enemy on collision
                    self.enemy_killed(enemy)
                    
        # Player collects powerups
        if self.player and self.player.alive():
            hits = pygame.sprite.spritecollide(self.player, self.powerups, True)
            for powerup in hits:
                self.player.apply_powerup(powerup.powerup_type)
                self.score += 50
                
        # Player collects XP
        if self.player and self.player.alive():
            hits = pygame.sprite.spritecollide(self.player, self.xp_orbs, True)
            for xp in hits:
                self.player.add_xp(xp.value)
                self.score += xp.value
                
    def enemy_killed(self, enemy):
        """Handle enemy death"""
        self.enemy_kill_count += 1
        self.score += enemy.score_value
        
        # Create explosion particles
        self.particle_system.create_explosion(enemy.rect.centerx, enemy.rect.centery, enemy.color)
        
        # Drop XP
        if random.random() < XP_DROP_CHANCE:
            xp = ExperienceOrb(enemy.rect.centerx, enemy.rect.centery)
            self.xp_orbs.add(xp)
            self.all_sprites.add(xp)
            
        # Drop powerup
        if random.random() < POWERUP_DROP_CHANCE:
            powerup = Powerup(enemy.rect.centerx, enemy.rect.centery)
            self.powerups.add(powerup)
            self.all_sprites.add(powerup)
            
        enemy.kill()
        
    def next_level(self):
        """Progress to next level"""
        self.level += 1
        self.enemy_kill_count = 0
        self.boss_active = False
        self.boss = None
        
        # Clear all enemies and projectiles
        self.enemies.empty()
        self.enemy_bullets.empty()
        self.powerups.empty()
        self.xp_orbs.empty()
        
        self.state = GameState.PLAYING
        
    def draw(self):
        """Render everything to screen"""
        self.screen.fill(BLACK)
        
        if self.state == GameState.MENU:
            self.draw_menu()
        elif self.state == GameState.PLAYING:
            self.draw_game()
        elif self.state == GameState.PAUSED:
            self.draw_game()
            self.draw_pause()
        elif self.state == GameState.GAME_OVER:
            self.draw_game()
            self.draw_game_over()
        elif self.state == GameState.LEVEL_COMPLETE:
            self.draw_game()
            self.draw_level_complete()
        elif self.state == GameState.LEVEL_UP:
            self.draw_game()
            self.draw_level_up_screen()
            
        pygame.display.flip()
        
    def draw_menu(self):
        """Draw main menu"""
        title = self.big_font.render("SPACE SHOOTER", True, WHITE)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
        self.screen.blit(title, title_rect)
        
        start_text = self.font.render("Press SPACE to Start", True, GREEN)
        start_rect = start_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.screen.blit(start_text, start_rect)
        
        quit_text = self.font.render("Press ESC to Quit", True, WHITE)
        quit_rect = quit_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 40))
        self.screen.blit(quit_text, quit_rect)
        
    def draw_game(self):
        """Draw main game screen"""
        # Draw background
        self.background.draw(self.screen)
        
        # Draw all sprites
        self.all_sprites.draw(self.screen)
        
        # Draw particles
        self.particle_system.draw(self.screen)
        
        # Draw UI
        if self.player and self.player.alive():
            self.ui.draw(self.screen, self.player, self.score, self.level)
            
        # Draw boss health bar if boss is active
        if self.boss_active and self.boss and self.boss.alive():
            self.ui.draw_boss_health(self.screen, self.boss)
            
    def draw_pause(self):
        """Draw pause overlay"""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        pause_text = self.big_font.render("PAUSED", True, WHITE)
        pause_rect = pause_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.screen.blit(pause_text, pause_rect)
        
        continue_text = self.font.render("Press P or ESC to Continue", True, WHITE)
        continue_rect = continue_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
        self.screen.blit(continue_text, continue_rect)
        
    def draw_game_over(self):
        """Draw game over screen"""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        game_over_text = self.big_font.render("GAME OVER", True, RED)
        game_over_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
        self.screen.blit(game_over_text, game_over_rect)
        
        score_text = self.font.render(f"Final Score: {self.score}", True, WHITE)
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.screen.blit(score_text, score_rect)
        
        retry_text = self.font.render("Press SPACE to Retry", True, GREEN)
        retry_rect = retry_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
        self.screen.blit(retry_text, retry_rect)
        
        menu_text = self.font.render("Press ESC for Menu", True, WHITE)
        menu_rect = menu_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 90))
        self.screen.blit(menu_text, menu_rect)
        
    def draw_level_complete(self):
        """Draw level complete screen"""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        complete_text = self.big_font.render("LEVEL COMPLETE!", True, GREEN)
        complete_rect = complete_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
        self.screen.blit(complete_text, complete_rect)
        
        score_text = self.font.render(f"Score: {self.score}", True, WHITE)
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.screen.blit(score_text, score_rect)
        
        next_text = self.font.render("Press SPACE for Next Level", True, YELLOW)
        next_rect = next_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
        self.screen.blit(next_text, next_rect)
        
    def draw_level_up_screen(self):
        """Draw level up upgrade selection screen"""
        # Semi-transparent overlay
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(220)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        # Title
        level_up_text = self.big_font.render("LEVEL UP!", True, YELLOW)
        level_up_rect = level_up_text.get_rect(center=(SCREEN_WIDTH // 2, 80))
        self.screen.blit(level_up_text, level_up_rect)
        
        # Instructions
        instruction_text = self.font.render("Choose an upgrade (Arrow keys + SPACE)", True, WHITE)
        instruction_rect = instruction_text.get_rect(center=(SCREEN_WIDTH // 2, 130))
        self.screen.blit(instruction_text, instruction_rect)
        
        # Draw upgrade boxes
        box_width = 220
        box_height = 200
        box_spacing = 30
        start_x = (SCREEN_WIDTH - (box_width * 3 + box_spacing * 2)) // 2
        start_y = 180
        
        for i, upgrade in enumerate(self.available_upgrades):
            x = start_x + (box_width + box_spacing) * i
            y = start_y
            
            # Box color (highlighted if selected)
            if i == self.selected_upgrade_index:
                box_color = YELLOW
                bg_color = (50, 50, 0)
            else:
                box_color = WHITE
                bg_color = (30, 30, 30)
            
            # Background
            pygame.draw.rect(self.screen, bg_color, (x, y, box_width, box_height))
            
            # Border (thicker if selected)
            border_width = 4 if i == self.selected_upgrade_index else 2
            pygame.draw.rect(self.screen, box_color, (x, y, box_width, box_height), border_width)
            
            # Upgrade name
            name_font = pygame.font.Font(None, 28)
            name_text = name_font.render(upgrade.name, True, box_color)
            name_rect = name_text.get_rect(center=(x + box_width // 2, y + 30))
            self.screen.blit(name_text, name_rect)
            
            # Divider line
            pygame.draw.line(self.screen, box_color, (x + 10, y + 55), (x + box_width - 10, y + 55), 1)
            
            # Description (word wrap)
            desc_font = pygame.font.Font(None, 20)
            words = upgrade.description.split()
            lines = []
            current_line = []
            
            for word in words:
                test_line = ' '.join(current_line + [word])
                if desc_font.size(test_line)[0] <= box_width - 20:
                    current_line.append(word)
                else:
                    if current_line:
                        lines.append(' '.join(current_line))
                    current_line = [word]
            if current_line:
                lines.append(' '.join(current_line))
            
            # Draw description lines
            desc_y = y + 80
            for line in lines:
                line_text = desc_font.render(line, True, LIGHT_GRAY)
                line_rect = line_text.get_rect(center=(x + box_width // 2, desc_y))
                self.screen.blit(line_text, line_rect)
                desc_y += 25
            
            # Selection indicator
            if i == self.selected_upgrade_index:
                indicator_text = self.big_font.render("▼", True, YELLOW)
                indicator_rect = indicator_text.get_rect(center=(x + box_width // 2, y + box_height + 30))
                self.screen.blit(indicator_text, indicator_rect)

