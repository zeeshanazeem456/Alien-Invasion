import pygame
from pygame.sprite import Sprite

class Bullet(Sprite):
    """A class to manage bullets fired from the ship with animation."""
    def __init__(self, ai_game):
        """Create a bullet object at the ship's current position."""
        super().__init__()
        self.screen = ai_game.screen  # Get the screen from the game instance
        self.settings = ai_game.settings  # Get settings for bullet speed/size
        self.ship = ai_game.ship  # Access the ship to get the initial position
        self.frames = [
            pygame.image.load(r"C:\Users\4STAR\Downloads\Zeeshan's Stuff\Alien_Invasion\Assets\Bullets\1.png"),
            pygame.image.load(r"C:\Users\4STAR\Downloads\Zeeshan's Stuff\Alien_Invasion\Assets\Bullets\2.png"),
            pygame.image.load(r"C:\Users\4STAR\Downloads\Zeeshan's Stuff\Alien_Invasion\Assets\Bullets\3.png"),
            pygame.image.load(r"C:\Users\4STAR\Downloads\Zeeshan's Stuff\Alien_Invasion\Assets\Bullets\4.png")
        ]
        
        # Resize the frames if needed
        self.frames = [pygame.transform.scale(frame, (15, 30)) for frame in self.frames]
        
        # Initialize the current frame index
        self.current_frame = 0
        
        # Get the rect of the first frame for positioning and collision detection
        self.rect = self.frames[self.current_frame].get_rect()
        self.rect.centerx = self.ship.rect.centerx  # Start the bullet from the center of the ship
        self.rect.top = self.ship.rect.top  # Position the bullet at the ship's top edge
        
        # Store the bullet's exact position as a float for smoother movement
        self.y = float(self.rect.y)
    
    def update(self):
        """Move the bullet upwards and animate it."""
        self.y -= self.settings.bullet_speed  # Move the bullet up by the bullet speed
        self.rect.y = self.y  # Update the rect's position to reflect the bullet's movement
        
        # Animate the bullet by cycling through the frames
        self.current_frame += 0.1  # Increment the frame index (slower = slower animation)
        if self.current_frame >= len(self.frames):  # Loop back to the first frame
            self.current_frame = 0
        
    def draw_bullet(self):
        """Draw the current frame of the bullet on the screen."""
        self.screen.blit(self.frames[int(self.current_frame)], self.rect)