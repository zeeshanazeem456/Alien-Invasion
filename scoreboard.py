import pygame.font
from game_stats import GameStats

class Scoreboard:
    """This is a class that manages the scores in the game"""
    def __init__(self,ai_game):
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        self.settings = ai_game.settings
        self.stats = GameStats(self)
        #font settings
        self.text_color = (30,30,30)
        self.font = pygame.font.SysFont(None,48)
        #prepare the initial scoreboard
        self.prep_score()
    
    def prep_score(self):
        score_str = str(f"Score: {int(self.stats.score)}")
        self.score_image = self.font.render(score_str,True,self.text_color,"green")
        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.screen_rect.right - 20
        self.score_rect.top = 20

    def show_score(self):
        self.screen.blit(self.score_image,self.score_rect)
        
    def increase_points(self, increment):
        self.stats.score += increment

    def reset_score(self):
        self.stats.score = 0