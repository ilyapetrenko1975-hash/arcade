import pygame
import random 
from apps.config import mv,FPS,WAITS,YELLOW,BACK,RED,GREEN,SCORES
from apps.models import LABEL,TextArea,Label

areas = []
for x in [200,1000]:
    for y in [500,100]:
        areas.append(Label(x,y))

clock = pygame.time.Clock()
score_label = TextArea(0,0,300,50)
time_label = TextArea(1200,0,300,50)
level_label = TextArea(600,0,300,50)
game_over_label = TextArea(0,0,1500,760, color=RED)
win_label = TextArea(0,0,1500,760, color=GREEN)
reload = Label(570,450,250,100)
new_level = Label(570,600,250,100)
menu_labels = [TextArea(200,70 * i + 100, height=70).set_text(f'Уровень {i + 1}') for i in range(len(WAITS))]

def clicker(game):
    global cards,SCORES,FPS
    x,y = 0,0
    score = 0
    level = 0
    WAIT = FPS * WAITS[level]
    time = 0
    menu = True
    wait = 0
    while game:
        pygame.display.update()
        clock.tick(FPS)
        mv.fill(BACK)
        reload.fill_color = YELLOW
        new_level.fill_color = YELLOW
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game = False
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                x,y = event.pos
                if menu:
                    for i,label in enumerate(menu_labels):
                        if label.collidepoint(x,y):
                            level = i
                            menu = False
                            label.text_color = RED
                            label.draw()
                            pygame.display.update()
                            pygame.time.wait(1500)

                for box in areas:
                    box.fill_color = YELLOW
                    score += box.click(event.pos)
                if reload.collidepoint(x,y):
                    score = 0
                    game = True
                    time = 0
                    reload.fill_color = GREEN
                    reload.draw(shift_x=10, shift_y=20)
                    continue
                if new_level.collidepoint(x,y):
                    score = 0 
                    game = True
                    time = 0
                    new_level.fill_color = GREEN
                    new_level.set_text('Next level')
                    new_level.draw(shift_x=10, shift_y=20)
                    level += 1
                    WAIT = FPS * WAITS[level]
                    continue
        if menu:
            for label in menu_labels:
                label.draw()
            continue
            

        if score >= SCORES[level]:
            win_label.set_text('YOU \'RE WINNER CHAMPION!', fsize=100)
            win_label.draw(shift_x = 220, shift_y = 320)
            reload.set_text('Play again', fsize=50)
            reload.draw(shift_x = 10, shift_y = 20)
            if level < len(WAITS) - 1:
                new_level.set_text('Next level', fsize=50)
                new_level.draw(shift_x=10, shift_y=20)
            continue
        if time >= 10:
            game_over_label.set_text('Game Over',fsize=100)
            game_over_label.draw(shift_x = 520, shift_y = 320)
            reload.set_text('Play again', fsize=50)
            reload.draw(shift_x = 10, shift_y = 20)
            continue                            
        if wait == 0:
            cards = random.randint(0, len(areas) - 1)
            wait = WAIT
            time += WAITS[level]
        else:
            wait -= 1
        for i,box in enumerate(areas):
            if i == cards:
                box.set_text(LABEL)
            else:
                box.set_text('')
            box.draw(55,35)

        score_label.set_text(f'Cчёт: {score}')
        score_label.draw(shift_x = 5, shift_y = 5)
        time_label.set_text(f'Время: {time} с.')
        time_label.draw(shift_x = 5, shift_y = 5)
        level_label.set_text(f'Уровень: {level + 1}')
        level_label.draw(shift_x = 5, shift_y = 5)
    return 0


        