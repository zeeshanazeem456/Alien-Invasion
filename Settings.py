class Settings:
    def __init__(self):
        self.screen_width = 900
        self.screen_height = 600
        #Ship Speed
        self.ship_speed = 1
        self.ship_limit = 1
        #bullet settings
        self.bullet_speed = 1.0
        self.bullet_width = 8
        self.bullet_height = 25
        self.bullet_color = (255,255,255)
        self.bullets_allowed = 100
        #Alien settings
        self.alien_speed = 1.0
        self.alien_points = 5
        #+1 to move rigt, -1 to move left
        self.fleet_direction = -1
        self.alien_animation_speed = 0.06
        self.fleet_drop_speed = 10
        #Game difficulty
        self.speedup_scale = 1.5
        self._alien_starting_position = 200
        self._initial_settings()

    def _initial_settings(self):
        self.ship_speed = 1.5
        self.bullet_speed = 1.0
        self.alien_speed = 1.0
        self.fleet_direction = 1
        self._alien_starting_position = 200

    def increase_Difficulty(self):
        self.ship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale
        self._alien_starting_position -= 50
