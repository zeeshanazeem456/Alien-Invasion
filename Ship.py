import pygame

class Ship:
    '''A class to look after the atrribute related to Ship'''
    def __init__(self,ai_game):
        self.screen = ai_game.screen
        self.screen_rect = ai_game.screen.get_rect()
        self.settings = ai_game.settings
        #Load the ship image and get it's rect
        self.image = pygame.image.load(r"C:\Users\4STAR\Downloads\Zeeshan's Stuff\Alien_Invasion\Assets\Voidstalker\PlayerRed_Frame_01_png_processed.png")
        self.rect = self.image.get_rect()
        self.rect.midbottom = self.screen_rect.midbottom

        #Store a float for the ship's exact horizontal position
        self.x = float(self.rect.x)
        #Movement flags
        self.moving_right = False
        self.moving_left = False

    def update(self):
        if self.moving_left == False and self.moving_right == False:
            self.image = pygame.image.load(r"C:\Users\4STAR\Downloads\Zeeshan's Stuff\Alien_Invasion\Assets\Voidstalker\PlayerRed_Frame_01_png_processed.png")
        if self.moving_right == True and self.rect.right < self.screen_rect.right:
            self.x += self.settings.ship_speed
            self.image = pygame.image.load(r"C:\Users\4STAR\Downloads\Zeeshan's Stuff\Alien_Invasion\Assets\Voidstalker\slideRight.png")
        elif self.moving_left == True and self.rect.left > 0:
            self.x -= self.settings.ship_speed
            self.image = pygame.image.load(r"C:\Users\4STAR\Downloads\Zeeshan's Stuff\Alien_Invasion\Assets\Voidstalker\PlayerRed_Frame_03_png_processed.png")
        self.rect.x = self.x

    def blitme(self):
        self.screen.blit(self.image,self.rect)

    def _center_ship(self):
        """Center the ship on the screen"""
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)