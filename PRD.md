# Space Shooter Game - Product Requirements Document

## Overview
A classic top-down space shooter game built with Pygame where players pilot a ship, defeat waves of enemies, collect powerups and experience, and face off against a boss at the end of each level.

## Core Gameplay
- **Genre**: Top-down scrolling space shooter
- **Perspective**: 2D top-down view
- **Target Platform**: Desktop (Windows, Mac, Linux via Pygame)

## Game Mechanics

### Player Ship
- **Position**: Starts at bottom of screen (controllable within bottom 2/3 of screen)
- **Controls**:
  - Arrow keys or WASD for movement
  - Spacebar for shooting
- **Capabilities**:
  - Move in 8 directions (or smooth 360° movement)
  - Fire projectiles upward
  - Take damage (health system)
  - Collect experience and powerups

### Enemies

#### Minions
- **Behavior**: Spawn from top of screen and scroll downward
- **Types**: 
  - Basic: Simple straight-line movement
  - Weaving: Side-to-side movement while descending
  - Shooting: Can fire back at player
- **Spawn**: Continuous waves, increasing difficulty over time
- **Drop**: Experience orbs and occasional powerups on death

#### Boss
- **Trigger**: Appears after defeating certain number of minions or time elapsed
- **Position**: Stays in top portion of screen
- **Behavior**:
  - Move side-to-side or in patterns
  - Multiple attack patterns
  - Higher health pool
  - Multiple phases (optional)
- **Reward**: Large experience drop, guaranteed powerup

### Progression System

#### Experience (XP)
- **Collection**: Dropped by enemies as collectible orbs (80% drop rate)
- **Level Up**: Every 100 XP
- **Level Up System**: 
  - Game pauses when player levels up
  - Player chooses 1 of 3 random upgrade options
  - Upgrades are mostly weapon-focused
  - Display XP bar showing progress to next level
  
#### Upgrade Options (on Level Up)
- **Weapon Upgrades**:
  - Rapid Fire / Gatling Gun (increase fire rate)
  - Heavy Bullets / Piercing Rounds (increase damage)
  - Multi-Shot / Spread Shot (fire more bullets)
- **Movement Upgrades**:
  - Speed Boost / Afterburner (increase speed)
- **Defensive Upgrades**:
  - Hull Plating / Reinforced Hull (increase max health)
  - Shield Generator (temporary invincibility)
  - Repair Kit (heal HP)
- **Utility Upgrades**:
  - XP Magnet (larger collection range)
  - Lucky Find (better powerup drops)

#### Powerups
- **Types**:
  - **Fire Rate**: Increase shooting speed
  - **Multi-shot**: Fire multiple projectiles
  - **Shield**: Temporary invincibility or extra hit points
  - **Speed Boost**: Increase movement speed
  - **Spread Shot**: Bullets fire in multiple directions
  - **Damage**: Increase bullet damage
- **Duration**: Temporary (timer-based) or permanent upgrades
- **Visuals**: Distinct icons/colors floating down screen

### Level Structure
1. **Wave Phase**: 
   - Continuous minion spawning
   - Increasing difficulty
   - Duration: 60-90 seconds or enemy count threshold
2. **Boss Phase**:
   - Boss appears at top
   - No more minion spawns (or reduced spawns)
   - Must defeat boss to complete level
3. **Next Level**: 
   - Difficulty increases
   - New enemy patterns
   - Player retains upgrades/progress

## Technical Requirements

### Core Systems
1. **Game Engine**: Pygame
2. **Resolution**: 800x600 or 1024x768 (configurable)
3. **Frame Rate**: 60 FPS
4. **Main Game Loop**:
   - Input handling
   - Game state updates
   - Collision detection
   - Rendering

### Game States
- Main Menu
- Playing
- Paused
- Game Over
- Level Complete
- Victory (boss defeated)

### Required Classes/Modules
- `Game`: Main game controller
- `Player`: Player ship entity
- `Enemy`: Base enemy class (minions inherit from this)
- `Boss`: Boss enemy class
- `Projectile`: Bullets/shots
- `Powerup`: Collectible items
- `ExperienceOrb`: XP collectibles
- `ParticleSystem`: Visual effects (optional)
- `UI`: HUD elements (health, score, XP)

## Visual Design

### Art Style
- **Option A**: Pixel art (retro aesthetic)
- **Option B**: Simple geometric shapes with vibrant colors
- **Option C**: Basic sprites with gradients

### Visual Elements
- Player ship: Distinct color (blue/green)
- Enemy minions: Red/orange tones
- Boss: Large, intimidating, distinct color
- Projectiles: Bright, easily visible
- Powerups: Color-coded by type
- Background: Scrolling star field or space texture

### UI Elements
- Health bar (top-left)
- Score/XP display (top-center)
- Level indicator (top-right)
- Powerup indicators (side or bottom)
- Boss health bar (appears during boss fight)

## Audio (Optional Phase 2)
- Background music (looping space theme)
- Sound effects:
  - Player shooting
  - Enemy destruction
  - Taking damage
  - Powerup collection
  - Boss appearance/defeat

## Collision System
- Player vs Enemy ships: Damage to player
- Player vs Enemy projectiles: Damage to player
- Player projectiles vs Enemies: Damage to enemies
- Player vs Powerups: Collect powerup
- Player vs XP orbs: Collect experience

## Difficulty Scaling
- **Per Level**:
  - Increase enemy spawn rate
  - Increase enemy speed
  - Introduce new enemy types
  - Increase boss health/damage
- **Balance**: Player powerups should keep pace with difficulty

## Win/Loss Conditions
- **Win**: Defeat the boss
- **Loss**: Player health reaches 0
- **Continue**: Option to restart level or return to menu

## Success Metrics (MVP)
- ✅ Player can move and shoot
- ✅ Enemies spawn and move correctly
- ✅ Collision detection works
- ✅ Boss appears and has distinct behavior
- ✅ At least 3 powerup types
- ✅ XP collection system
- ✅ Game over and win states
- ✅ Fun gameplay loop (playtest)

## Phase 1: MVP Features
1. Basic player movement and shooting
2. Simple minion enemies (one type)
3. Basic boss (simple pattern)
4. 2-3 powerup types
5. XP orbs (visual only or simple counter)
6. Collision detection
7. Health system
8. Basic UI
9. Game over screen

## Phase 2: Polish
1. Multiple enemy types
2. More powerups
3. Level progression system
4. Particle effects
5. Sound effects and music
6. Menu system
7. High score tracking
8. Better boss patterns

## Technical Notes
- Use sprite groups for efficient rendering and collision detection
- Implement object pooling for projectiles if performance issues arise
- Keep game logic separate from rendering
- Use delta time for frame-independent movement
- Consider config file for balance tuning

## Future Enhancements
- Multiple levels with different backgrounds
- Different boss types
- Permanent upgrades between runs
- Local multiplayer
- Difficulty settings
- Achievement system

