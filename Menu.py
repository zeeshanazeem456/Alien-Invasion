import pygame
from Button_Menu import button
from Settings import Settings
from leaderboard import Leaderboard

class MainMenu:
    def __init__(self, screen):
        self.screen = screen
        self.name = ""
        self.flag_leaderboard = False
        self.font = pygame.font.SysFont("comicsans",30)
        self.settings = Settings()
        self.running = True
        self.Top_scores = list()
        self.leaderboard = Leaderboard()
        self.start_button = button(self.screen, "Start Game", (self.screen.get_width() // 2, self.screen.get_height() // 2 - 50), self.start_game)
        self.quit_button = button(self.screen, "Quit", (self.screen.get_width() // 2, self.screen.get_height() // 2 + 100), self.quit_game)
        self.leaderboard_button = button(self.screen, "Leaderboard", (self.screen.get_width() // 2, self.screen.get_height() // 2 + 20), self.quit_game)

    def start_game(self):
        self.name = self.prompt_name()
        if self.name.strip() == "":
            return
        self.running = False  # Exit the main menu and start the game

    def quit_game(self):
        pygame.quit()
        quit()

    def draw(self):
        self.image_bg = pygame.image.load("Assets\menu_image.jpg")
        self.image_bg = pygame.transform.scale(self.image_bg, (self.settings.screen_width,self.settings.screen_height))
        self.bg_rect = self.image_bg.get_rect()
        self.bg_rect.center = (self.settings.screen_width// 2,self.settings.screen_height // 2)
        #title_text = self.font.render("Space Dodger", True, (255, 5, 255))  
        self.game_name = pygame.image.load("Assets/game_name.png")
        name_rect = (230,100)#self.game_name.get_rect()#((self.settings.screen_width - self.game_name.get_width())//2,self.settings.screen_height // 50)
        self.game_name = pygame.transform.scale(self.game_name, (self.settings.screen_width * 0.5,self.settings.screen_height//5))
        self.bg_rect = self.image_bg.get_rect()
        self.screen.blit(self.image_bg, self.bg_rect)
        self.screen.blit(self.game_name,name_rect)
        #self.screen.blit(title_text, (self.screen.get_width() // 2 - title_text.get_width() // 2, 100))

        self.start_button.draw()
        self.leaderboard_button.draw()
        self.quit_button.draw()
        if self.flag_leaderboard == True:
            self.draw_leaderboard_screen(self.screen,self.Top_scores)
        pygame.display.update()

    def run(self):
         while self.running:
            self.draw()
            self.handle_events()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.quit_game()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if self.start_button.rect.collidepoint(event.pos):
                    self.start_game()
                elif self.quit_button.rect.collidepoint(event.pos):
                    self.quit_game()
                elif self.leaderboard_button.rect.collidepoint(event.pos):
                     self.Top_scores= self.leaderboard.get_leaderboard()
                     print("\n==> Sorted Leaderboard <==")
                     for i, (self.name, score) in enumerate(self.Top_scores, start=1):
                         print(f"{i}. {self.name} - {score}" ) 
                     self.flag_leaderboard = True 
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.flag_leaderboard = False
                    
    def prompt_name(self):
        import time
        self.name = ""
        font = pygame.font.Font("Assets/brownie-stencil-font/font.ttf", 26)  # Use any cool .ttf font you have
        input_box = pygame.Rect(100, 300, 600, 60)
        box_color = (0, 255, 255)
        text_color = (255, 255, 255)
        bg_top = (10, 10, 40)
        bg_bottom = (25, 25, 112)
        
        cursor_visible = True
        cursor_timer = 0
        cursor_interval = 500  # ms

        glow_offset = 0
        glow_direction = 1

        clock = pygame.time.Clock()

        while True:
            dt = clock.tick(60)
            cursor_timer += dt
            glow_offset += glow_direction * 0.5
            if glow_offset > 10 or glow_offset < 0:
                glow_direction *= -1

            if cursor_timer >= cursor_interval:
                cursor_timer = 0
                cursor_visible = not cursor_visible

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.quit_game()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN and self.name.strip("`") != "":
                        return self.name.strip()
                    elif event.key == pygame.K_BACKSPACE:
                        self.name = self.name[:-1]
                    else:
                        if len(self.name) < 90 and event.unicode.isprintable():
                            self.name += event.unicode

            # Draw vertical gradient background
            for y in range(self.screen.get_height()):
                r = bg_top[0] + (bg_bottom[0] - bg_top[0]) * y // self.screen.get_height()
                g = bg_top[1] + (bg_bottom[1] - bg_top[1]) * y // self.screen.get_height()
                b = bg_top[2] + (bg_bottom[2] - bg_top[2]) * y // self.screen.get_height()
                pygame.draw.line(self.screen, (r, g, b), (0, y), (self.screen.get_width(), y))

            # Input text + blinking cursor
            display_text = self.name
            if cursor_visible:
                display_text += "|"

            full_text = "Enter Your Name: " + display_text
            while font.size(full_text)[0] > input_box.width - 20:
                self.name = self.name[:-1]
                display_text = self.name + ("|" if cursor_visible else "")
                full_text = "Enter Your Name: " + display_text

            # Glowing input box
            glow_color = (box_color[0], box_color[1], box_color[2], 128)
            pygame.draw.rect(self.screen, (30, 30, 30), input_box, border_radius=12)
            pygame.draw.rect(self.screen, (box_color[0], box_color[1], box_color[2]), input_box, width=4, border_radius=12)

            # Render text with shadow
            shadow_surface = font.render(full_text, True, (0, 0, 0))
            self.screen.blit(shadow_surface, (input_box.x + 6, input_box.y + 6))
            text_surface = font.render(full_text, True, text_color)
            self.screen.blit(text_surface, (input_box.x + 4, input_box.y + 4))

            pygame.display.flip()

    def update_leaderboard(self,name,score):
        self.leaderboard.add_entry(name, score)

    def get_name(self):
        return self.name
    
    def draw_leaderboard_screen(self,screen, score_board):
        self.image_bg = pygame.image.load("Assets\Menu_bg.jpg")
        #self.image_bg = pygame.transform.scale(self.image_bg, (self.settings.screen_width,self.settings.screen_height))
        self.bg_rect.center = (self.settings.screen_width// 2,self.settings.screen_height // 2)
        self.screen.blit(self.image_bg, self.bg_rect)
        font = pygame.font.SysFont(None, 48)
        small_font = pygame.font.SysFont(None, 36)

        title = font.render("==> Leaderboard <==", True, (255,255,255))
        screen.blit(title, (screen.get_width() // 2 - title.get_width() // 2, 50))

        entries = self.leaderboard.get_leaderboard()
        for i, (name, score) in enumerate(entries[:10]): 
            text = small_font.render(f"{i+1}. {name} - {score}", True, (255,255,255))
            screen.blit(text, (100, 120 + i * 40))
        keys = pygame.key.get_pressed()
        if keys[pygame.K_ESCAPE]:
                self.flag_leaderboard = False
        pygame.display.flip() 