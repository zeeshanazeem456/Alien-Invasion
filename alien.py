import pygame
from pygame.sprite import Sprite
import random

class Alien(Sprite):

    def __init__(self,ai_game):
        #Initialize the alien and it's starting point
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings

        #Loading the Alien texture(Frames) and setting it's values
        self.Frames = [
            pygame.image.load(r"C:\Users\4STAR\Downloads\Zeeshan's Stuff\Alien_Invasion\Assets\alien\1.png"),
            pygame.image.load(r"C:\Users\4STAR\Downloads\Zeeshan's Stuff\Alien_Invasion\Assets\alien\2.png"),
            pygame.image.load(r"C:\Users\4STAR\Downloads\Zeeshan's Stuff\Alien_Invasion\Assets\alien\3.png"),
            pygame.image.load(r"C:\Users\4STAR\Downloads\Zeeshan's Stuff\Alien_Invasion\Assets\alien\4.png"),
            pygame.image.load(r"C:\Users\4STAR\Downloads\Zeeshan's Stuff\Alien_Invasion\Assets\alien\5.png"),
            pygame.image.load(r"C:\Users\4STAR\Downloads\Zeeshan's Stuff\Alien_Invasion\Assets\alien\6.png"),
            pygame.image.load(r"C:\Users\4STAR\Downloads\Zeeshan's Stuff\Alien_Invasion\Assets\alien\7.png"),
            pygame.image.load(r"C:\Users\4STAR\Downloads\Zeeshan's Stuff\Alien_Invasion\Assets\alien\8.png"),
            pygame.image.load(r"C:\Users\4STAR\Downloads\Zeeshan's Stuff\Alien_Invasion\Assets\alien\9.png"),
            pygame.image.load(r"C:\Users\4STAR\Downloads\Zeeshan's Stuff\Alien_Invasion\Assets\alien\10.png"),
            pygame.image.load(r"C:\Users\4STAR\Downloads\Zeeshan's Stuff\Alien_Invasion\Assets\alien\11.png"),
        ]

        #Generate random number of frames for different aliens
        self.current_frame = random.randint(0,10)
        #Initially konsa Frame shoro ho aur image ke size ke leye rect
        self.image = self.Frames[int(self.current_frame)]
        self.rect = self.image.get_rect()

        #Shoro ka position
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height
        self.x = float(self.rect.x)

    def update(self):
        #Method to animate the alien and manage the movements
        #For movement (left and right) :
        self.x += self.settings.alien_speed * self.settings.fleet_direction
        #for Controlling the speed of frames or animation
        self.current_frame += self.settings.alien_animation_speed
        #for reseting the frames
        if self.current_frame >= len(self.Frames):
            self.current_frame = 0
        #for changing the frame
        self.image = self.Frames[int(self.current_frame)]
        #self.x +=self.settings.alien_speed
        self.rect.x = self.x
        
    def draw_alien(self):
        self.screen.blit(self.image,self.rect)

    def check_edges(self):
        """Returns true if the alien touch the edge of the screen"""
        screen_rect = self.screen.get_rect()
        if self.rect.right >= screen_rect.right or self.rect.left <=0:
            return True