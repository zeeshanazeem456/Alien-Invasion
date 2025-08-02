class Settings:
    def __init__(self):
        self.screen_width = 900
        self.screen_height = 600
        #Ship Speed
        self.ship_speed = 1
        self.ship_limit = 3
        #bullet settings
        self.bullet_speed = 1.0
        self.bullet_width = 8
        self.bullet_height = 25
        self.bullet_color = (255,255,255)
        self.bullets_allowed = 15
        #Alien settings
        self.alien_speed = 1.0
        #+1 to move rigt, -1 to move left
        self.fleet_direction = -1
        self.alien_animation_speed = 0.06
        self.fleet_drop_speed = 10