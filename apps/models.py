import pygame
from apps.config import mv,BACK,BLACK,DARK_BLUE,GREEN,YELLOW,RED,LABEL

class Area:
    def __init__(self, x, y, width = 300, height = 150, color = BACK):
        self.rect = pygame.Rect(x, y, width, height)
        self.fill_color = color

    def draw(self):
        pygame.draw.rect(mv, self.fill_color, self.rect)

    def collidepoint(self, x, y):
        return self.rect.collidepoint(x,y)
    
class TextArea(Area):
    def set_text(self, text, fsize = 55, color=BLACK):
        self.text_color = color
        self.fsize = fsize
        self.text = text
        return self
        
    def draw(self, shift_x = 0, shift_y = 0):
        super().draw()
        self.image = pygame.font.Font(None, self.fsize).render(self.text, True, self.text_color)
        mv.blit(self.image,(self.rect.x + shift_x, self.rect.y + shift_y))

class Label(TextArea):
    def __init__(self, x, y, width=300, height=150, color=DARK_BLUE):
        super().__init__(x + 20, y + 20, width - 40, height - 40, color=YELLOW)
        self.frame = pygame.rect.Rect(x,y, width, height)
        self.frame_color = color
        self.text = ''

    def draw(self, shift_x=0, shift_y=0):
        pygame.draw.rect(mv, self.frame_color, self.frame)
        return super().draw(shift_x, shift_y)
    
    def click(self, position):
        if self.collidepoint(*position):
            if self.text == LABEL:
                self.fill_color = GREEN
                return 1
            self.fill_color = RED 
            return -1
        return 0
                
    def choose(self, position):
        if self.collidepoint(*position):
            self.fill_color = GREEN
            return True