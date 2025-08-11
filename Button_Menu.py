import pygame

class button:
    def __init__(self, screen, text, position, action):
        self.screen = screen
        self.text = text
        self.position = position
        self.action = action
        self.font = pygame.font.Font(None, 40)
        self.rect = None
        self.default_color = (94, 24, 146)
        self.hover_color = (150, 50, 200)  

    def draw(self):
        button_text = self.font.render(self.text, True, (255, 255, 255))
        button_rect = button_text.get_rect(center=self.position)
        self.rect = button_rect.inflate(30, 30)  
        mouse_pos = pygame.mouse.get_pos()
        if self.rect.collidepoint(mouse_pos):
            color = self.hover_color
        else:
            color = self.default_color
        pygame.draw.rect(self.screen, color, self.rect, border_radius=10)
        self.screen.blit(button_text, button_rect)

    def click(self):
        if self.rect and self.rect.collidepoint(pygame.mouse.get_pos()):
            self.action()
