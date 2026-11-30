import pygame
from apps.fast_clicker import Label,clicker
from apps.config import mv,FPS,YELLOW,BACK
from apps.questions import question_funk
pygame.init()
# BLACK = (0,0,0)
# BACK = (200,255,255)

clicker_game = Label(100,100)
clicker_game.set_text('Fast clicker', fsize=53)

question_game = Label(950,100)
question_game.set_text('Q/A', fsize=53)

game = True
name_game = 0
clock = pygame.time.Clock()


while game:
    pygame.display.update()
    clock.tick(FPS)
    mv.fill(BACK)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game = False
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            clicker_game.fill_color = YELLOW
            question_game.fill_color = YELLOW
            if clicker_game.choose(event.pos):
               clicker_game.draw(shift_x=25, shift_y=40)
               name_game = 1 
            if question_game.choose(event.pos):
                question_game.draw(shift_x=30, shift_y=40)
                name_game = 2
            pygame.time.wait(1000)
    if name_game == 0:
        clicker_game.draw(shift_x=25, shift_y=40)
        question_game.draw(shift_x=30,shift_y=40)
    if name_game == 1:
        name_game = clicker(game)
    elif name_game == 2:
        name_game = question_funk(game)



