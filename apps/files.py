questions = ['Где находится Кабо-Верде?', 'Сколько голов забил Мбаппе сегодня ночью?', 'Кто получил травму в матче ПСЖ vs Барса из команды ПСЖ?', 'В каком году вышел Angry birds?', 'В каком году роблокс начал умирать и из-за чего?']
answers = ['Оно находится в Aтлантическом океане, неподалёку с Африкой', 'Он забил 2 гола Барсе', 'Травму получил Хвича, на 6-9 месяцев реaбилетации', 'Он вышел в 2009 году', 'Он начал умирать в мае 2025 года, из-за появления брейнротов' ]
def add_qa():
    with open('qa.txt','w',encoding='utf-8') as file:
        for question in questions:
            file.write(f'q | {question}\n')
        for answer in answers:
            file.write(f'a | {answer}\n')
def get_qa():
    with open('qa.txt','r',encoding='utf-8') as file:
        dictionary = {
            'questions': [],
            'answers': []
        }
        for line in file:
            tp, text = line.strip().split(' | ')
            if tp == 'q':
                dictionary['questions'].append(text)
            elif tp == 'a':
                dictionary['answers'].append(text)
        return dictionary
# dictionary = get_qa()
# print(dictionary)