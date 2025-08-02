import pygame

class GameStats:
    """To Track Stats for the game"""
    def __init__(self,ai_game):
        self.settings = ai_game.settings
        self.reset_stats()

        #Check active state
        self.game_active = False
    def reset_stats(self):
        """Initialize statistics that can change during the game"""
        self.ships_left = self.settings.ship_limit
