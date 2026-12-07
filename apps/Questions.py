import pygame
import random
from apps.config import mv,FPS,BACK,BLUE,WHITE
from apps.models import TextArea
from apps.files import get_qa



clock = pygame.time.Clock()
question = TextArea(200,200, 1000, 150, color=BLUE)
question.set_text('Вопрос', fsize=50,color=WHITE)

answer = TextArea(200,400, 1000,150, color=BLUE)
answer.set_text('Ответ', fsize=50,color=WHITE)
# questions = ['Где находится Кабо-Верде?', 'Сколько голов забил Мбаппе сегодня ночью?', 'Кто получил травму в матче ПСЖ vs Барса из команды ПСЖ?', 'В каком году вышел Angry birds?', 'В каком году роблокс начал умирать и из-за чего?']
# answers = ['Оно находится в Aтлантическом океане, неподалёку с Африкой', 'Он забил 2 гола Барсе', 'Травму получил Хвича, на 6-9 месяцев реaбилетации', 'Он вышел в 2009 году', 'Он начал умирать в мае 2025 года, из-за появления брейнротов' ]
a,q = -1, -1
data = get_qa()

def question_funk(game):
    while game:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    q = random.randint(0,len(data['questions'])-1)
                    question.set_text(data['questions'][q],fsize=30,color=WHITE)
                if event.key == pygame.K_a:
                    a  = random.randint(0, len(data['answers'])-1)
                    answer.set_text(data['answers'][a],fsize=30,color=WHITE)

        mv.fill(BACK)
        question.draw( shift_y=55)
        answer.draw( shift_y=55)
        pygame.display.update()
        clock.tick(FPS)
    return 0 
    
    