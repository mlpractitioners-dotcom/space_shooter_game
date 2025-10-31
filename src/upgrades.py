"""
Upgrade system for player progression
"""
import random


class Upgrade:
    """Represents a single upgrade option"""
    
    def __init__(self, name, description, upgrade_type, value):
        """
        Initialize an upgrade
        
        Args:
            name: Display name
            description: What the upgrade does
            upgrade_type: Type of upgrade (for applying it)
            value: The value/amount of the upgrade
        """
        self.name = name
        self.description = description
        self.upgrade_type = upgrade_type
        self.value = value


class UpgradeManager:
    """Manages available upgrades and selections"""
    
    # All possible upgrades
    UPGRADE_POOL = [
        # Weapon upgrades
        Upgrade("Rapid Fire", "Increase fire rate by 20%", "fire_rate", 0.8),
        Upgrade("Heavy Bullets", "Increase bullet damage by 50%", "damage", 1.5),
        Upgrade("Multi-Shot", "Fire an additional bullet", "multi_shot", 1),
        Upgrade("Piercing Rounds", "Bullets deal more damage", "damage", 1.3),
        Upgrade("Spread Shot", "Increase bullet spread", "spread", 1),
        Upgrade("Gatling Gun", "Fire much faster", "fire_rate", 0.6),
        
        # Movement upgrades
        Upgrade("Speed Boost", "Increase movement speed by 30%", "speed", 1.3),
        Upgrade("Afterburner", "Move much faster", "speed", 1.5),
        
        # Defensive upgrades
        Upgrade("Hull Plating", "Increase max health by 30", "max_health", 30),
        Upgrade("Shield Generator", "Gain temporary invincibility", "temp_shield", 5),
        Upgrade("Repair Kit", "Restore 50 HP", "heal", 50),
        Upgrade("Reinforced Hull", "Increase max health by 50", "max_health", 50),
        
        # XP/Score upgrades
        Upgrade("XP Magnet", "Increase XP collection range", "xp_range", 1.5),
        Upgrade("Lucky Find", "Increase powerup drop rate", "powerup_chance", 1.3),
    ]
    
    @staticmethod
    def get_random_upgrades(count=3):
        """
        Get random upgrade options
        
        Args:
            count: Number of upgrades to return
            
        Returns:
            List of Upgrade objects
        """
        return random.sample(UpgradeManager.UPGRADE_POOL, min(count, len(UpgradeManager.UPGRADE_POOL)))
    
    @staticmethod
    def apply_upgrade(player, upgrade):
        """
        Apply an upgrade to the player
        
        Args:
            player: Player object
            upgrade: Upgrade object to apply
        """
        if upgrade.upgrade_type == "fire_rate":
            player.fire_rate = int(player.fire_rate * upgrade.value)
            player.fire_rate = max(50, player.fire_rate)  # Minimum fire rate
            
        elif upgrade.upgrade_type == "damage":
            player.bullet_damage = int(player.bullet_damage * upgrade.value)
            
        elif upgrade.upgrade_type == "multi_shot":
            player.multi_shot = min(player.multi_shot + upgrade.value, 5)
            
        elif upgrade.upgrade_type == "speed":
            player.speed = player.speed * upgrade.value
            
        elif upgrade.upgrade_type == "max_health":
            player.max_health += upgrade.value
            player.health += upgrade.value  # Also heal
            
        elif upgrade.upgrade_type == "heal":
            player.health = min(player.health + upgrade.value, player.max_health)
            
        elif upgrade.upgrade_type == "temp_shield":
            player.invincible = True
            player.invincible_timer = upgrade.value * 60  # Convert seconds to frames
            
        elif upgrade.upgrade_type == "spread":
            player.multi_shot = min(player.multi_shot + 1, 5)
            
        elif upgrade.upgrade_type == "xp_range":
            player.xp_collection_range = upgrade.value
            
        elif upgrade.upgrade_type == "powerup_chance":
            # Store this on the player for game to use
            if not hasattr(player, 'powerup_drop_multiplier'):
                player.powerup_drop_multiplier = 1.0
            player.powerup_drop_multiplier *= upgrade.value



