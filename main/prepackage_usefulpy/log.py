import time

current_time = time.strftime("%H:%M:%S", time.localtime())

def blank(n=1):
    for i in range(int(n)):
        print('')

def add(Message, n=3):
    Message = f'# <{current_time}>, {Message} #'
    blank(n)
    print(Message)
    tags = []
    for i in range(len(Message)):
        tags.append('-')
    print(''.join(tags))
    blank()

def error(Message, n=3):
    Message = f'<{current_time}> -{Message}-'
    blank(n)
    print(Message)
    tags = []
    for i in range(len(Message)):
        tags.append('-')
    print(''.join(tags))
    blank()