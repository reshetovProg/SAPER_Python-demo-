import random
from config import level_map
# 0 - пусто
# 1 - бомба
game_level=1 #1 - 4*4 2 - 5*5 3 - 6*6
field=[]
def create_field(size):
    field=[[0 for j in range (size)] for i in range (size)]
    # for i in range(size):
    #     field.append([])
    #     for j in range (size):
    #         field[i].append(0)
    return field

def show_field():
    for i in field:
        for j in i:
            print(j,end=" ")
        print()

def show_without_bombs():
    for i in field:
        for j in i:
            print(j if j!=2 else 0,end=" ")
        print()

def player_step():
    try:
        field_size = level_map[game_level]
        row = int(input("введите номер строки: "))
        if row not in range(1, field_size + 1):
            raise Exception()
        column = int(input("введите номер столбца: "))
        if column not in range(1, field_size + 1):
            raise Exception()

        return [row-1, column-1]
    except:
        print("некорректное данные")
        player_step()

def generate_bomb():
    size = len(field)
    count_bombs = int(size*size*0.2)
    while count_bombs>0:
        row = random.randint(0,size-1)
        column = random.randint(0,size-1)
        if field[row][column]==2:
            continue
        field[random.randint(0,size-1)][random.randint(0,size-1)]=2
        count_bombs-=1
def check(coord):
    if field[coord[0]][coord[1]]==2:
        game_over()
    else:
        field[coord[0]][coord[1]]=1

def game_over():
    print("проиграл")
    show_field()
    exit()

def game():
    global game_level, field
    try:
        game_level = int(input("введите уровень игры (1/2/3): "))
        if game_level not in [1,2,3]:
            raise Exception()
    except:
        print("некорректное данные")
        game()

    field_size = level_map[game_level]
    field = create_field(field_size)
    show_without_bombs()
    # step=player_step()
    # field[step[0]][step[1]]=1
    generate_bomb()
    size = len(field)
    count_bombs = int(size * size * 0.2)
    open_node=0
    while open_node<(size*size-count_bombs):
        check(player_step())
        show_without_bombs()
        open_node+=1

if __name__ == '__main__':
    game()