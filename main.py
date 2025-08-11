import sys
import pygame
from time import sleep
from Ship import Ship
from Settings import Settings
from Bullet import Bullet
from alien import Alien
from game_stats import GameStats
from button import button
from Menu import MainMenu
from scoreboard import Scoreboard

class AlienInvasion:
    """This class manages game assets and behaviour."""
    def __init__(self):
        """Initiate a game and create game assets"""
        pygame.init()
        #For settings
        self.bullets = pygame.sprite.Group()
        self.settings = Settings()
        self.screen = pygame.display.set_mode((self.settings.screen_width,self.settings.screen_height))
        self.menu = MainMenu(self.screen)
        self.menu.run()
        self.scorebaord = Scoreboard(self)
        #Making an instance for the game statistics
        self.stats = GameStats(self)
        #For Ship
        self.ship = Ship(self)
        #For Aliens
        self.aliens = pygame.sprite.Group()
        self._create_fleet()
        pygame.display.set_caption("Alien Invasion")
        #Create Play button
        self.play_button = button(self,"Play")
        #To add background Image 
        self.background = pygame.image.load("Assets/bg_4.jpg")
        self.background = pygame.transform.scale(self.background, (900, 600))
        #For number of Bullets fired
        self.num_of_bullets_fired = 0
        self.missile_sound = pygame.mixer.Sound("Assets/sound/missile.mp3")
        self.Theme_sound = pygame.mixer.Sound("Assets/sound/Theme.mp3")
        self.Theme_sound.set_volume(0.4)
        self.missile_sound.set_volume(0.3)
        self.bg_y = 0
        self.alien_sound = pygame.mixer.Sound("Assets/sound/dead_1.mp3")
        self.alien_sound.set_volume(1.5)
        self.alien_sound.set_volume(0.3)
        self.hit_sound = pygame.mixer.Sound("Assets/sound/hit.wav")

    def run_game(self):  
        '''Starting the game loop''' 
        self.Theme_sound.play()
        while True:
            #To load keys and mouse events
            self._check_events()
            if self.stats.game_active:
                 self.ship.update()
                 self._update_bullets()
                 #this function update the aliens movements and animation
                 self._update_aliens()
                 self.check_alien_bottom()
            #Make the most recently drawn screen visible
            self._update_screen()

    def _check_events(self):
        #Respon to keypresses and mouse events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                 pygame.quit()
                 sys.exit()
            elif event.type == pygame.KEYDOWN:
                    self._check_keydown_events(event)
            elif event.type ==pygame.KEYUP:
                    self._check_keyup_events(event)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                 mouse_pos = pygame.mouse.get_pos()
                 self._check_play_button(mouse_pos)

    def _check_play_button(self,mouse_pos):
         #To detect the mouse's placement over the button
         button_clicked = self.play_button.rect.collidepoint(mouse_pos)
         if button_clicked and not self.stats.game_active:
              self.stats.game_active = True
              self.Theme_sound.play()
              self.stats.reset_stats()
              self.scorebaord.prep_score()
              self.settings._initial_settings()
              #reset bullets and aliens
              self.aliens.empty()
              self.bullets.empty()
              #Recreate the entire fleet and bring the ship to center of the screen  
              self._create_fleet()
              self.ship._center_ship()   
              #Hide the mouse
              pygame.mouse.set_visible(False) 

    def _check_keydown_events(self,event):
        """Respond to keypresses"""
        if event.key == pygame.K_RIGHT:
            #Move the Ship to Right
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            #Move the Ship to Left
            self.ship.moving_left = True
        elif event.key == pygame.K_q:
             sys.exit()
        elif event.key == pygame.K_SPACE: 
             self.missile_sound.play()
             self.num_of_bullets_fired += 1
             self._fire_bullet()

    def _fire_bullet(self):
         #Limiting the number of bullets fired
         if self.num_of_bullets_fired <= self.settings.bullets_allowed:
             new_bullet = Bullet(self)
             self.bullets.add(new_bullet)

    def _update_bullets(self):
         """Update position of the bullets and get rid of old bullets"""
         self.bullets.update()

         #get rid of bullets that disappear
         for bullet in self.bullets.copy():
              if bullet.rect.bottom <= 0:
                   self.bullets.remove(bullet)

         #Check colision between both groups
         self.check_collision_between_bullet_and_alien()
     
    def check_collision_between_bullet_and_alien(self):
           collisions = pygame.sprite.groupcollide(self.bullets,self.aliens,True,True)
           if collisions:
                self.alien_sound.play()
                self.scorebaord.increase_points(self.settings.alien_points)
                self.scorebaord.prep_score()
           if not self.aliens:
               self.bullets.empty()
               self._create_fleet()
               print("Difficulty Increased!")
               self.settings.increase_Difficulty()
               self.settings.bullets_allowed += 25

    def _ship_hit(self):
         """The respond to alien-ship collision"""
         if self.stats.ships_left > 0:    
                self.hit_sound.play()    
                #decrease the number of ships left
                self.stats.ships_left -= 1
                #get rid of remaining aliens and ship
                self.aliens.empty()
                self.bullets.empty()
                #Create new fleet and ship
                self._create_fleet()
                self.ship._center_ship()
                #pause
                self.settings.bullets_allowed += 20
                sleep(0.5)
         else:
              self.stats.game_active = False
              pygame.mouse.set_visible(True)
              self.num_of_bullets_fired = 0
              self.menu.update_leaderboard(self.menu.get_name(),self.scorebaord.stats.score)
              

    def check_alien_bottom(self):
         """To check if alien hits the bottom of the screen"""
         screen_rect = self.screen.get_rect()
         for alien in self.aliens.sprites():
              if alien.rect.bottom >= screen_rect.bottom:
                   #Self destruction
                   self._ship_hit()
                   break

    def _update_aliens(self):
         """Update the position of the alien fleet"""
         self._check_fleet_edges()
         self.aliens.update()

         #Checks collision between alien and ship
         if pygame.sprite.spritecollideany(self.ship,self.aliens):
              self._ship_hit()
 
 
    def _create_fleet(self):
         """To create a fleet of aliens"""
         #Make an alien
         alien = Alien(self)
         #this retruns the width of one alien
         alien_width,alien_height = alien.rect.size
         #this calculates the available screen space if two aliens are excluded(For Margens)
         available_space_x = self.settings.screen_width - (2 * alien_width)
         #This calculates the number of aliens that can fit on the screen(excluding the Margins)
         number_of_aliens_x = available_space_x // (2 * alien_width)

         #To calculate the number of rows that can fit in our screen Vertically
         ship_height = self.ship.rect.height
         available_space_y = self.settings.screen_height - (alien_height * 3) - ship_height
         number_of_rows_of_aliens = available_space_y // ( 2 * alien_height)

         #TO create a row of aliens(row = ->)
         for row_number in range(number_of_rows_of_aliens):
              for alien_number in range(number_of_aliens_x+1):
                   self._create_alien(alien_number,row_number)

    def _create_alien(self,alien_number,row_number):
         #create an alien
         alien = Alien(self)
         #to get the size of alien's image
         alien_width,alien_height = alien.rect.size
         #position the alien
         alien.x = alien_width + 2 * alien_width * alien_number
         alien.rect.x = alien.x
         #To place the aliens in the space with a gap of alien's height
         alien.rect.y = -(self.settings._alien_starting_position) + alien_height + 2 *alien_height * row_number
         #add alien to the group
         self.aliens.add(alien)

    def _check_fleet_edges(self):
         """Respond when the alein touches the edge of the screen"""
         for alien in self.aliens.sprites():
              if alien.check_edges(): 
                   self._change_fleet_direction()
                   break
    
    def _change_fleet_direction(self):
         """Drop the entire fleet and chagne the direction"""
         for alien in self.aliens.sprites():
              alien.rect.y += self.settings.fleet_drop_speed
         self.settings.fleet_direction *= -1
        
    def _check_keyup_events(self,event):
        if event.key == pygame.K_LEFT:
            #Move the Ship to the Left
             self.ship.moving_left = False
        elif event.key == pygame.K_RIGHT:
             #Move the Ship to the Right
             self.ship.moving_right = False
    
    def _update_screen(self):
          # Scroll the background
        self.bg_y += 1  # Adjust scroll speed (e.g. 1 pixel per frame)
        if self.bg_y >= self.background.get_height():
          self.bg_y = 0
        self.screen.blit(self.background, (0, self.bg_y))
        self.screen.blit(self.background, (0, self.bg_y - self.background.get_height()))
        for bullet in self.bullets.sprites():
             bullet.draw_bullet()
        self.ship.blitme()
        self.aliens.draw(self.screen)
        self.scorebaord.show_score()
        #Draw the play button only if the game is inactive
        if not self.stats.game_active:
             self.screen.blit(self.background, (0, self.bg_y))
             self.screen.blit(self.background, (0, self.bg_y - self.background.get_height()))
             self.play_button.draw_button()
             self.scorebaord.reset_score()
             self.Theme_sound.stop()
        pygame.display.flip()

if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()