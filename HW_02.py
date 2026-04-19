import random

ROW_DATA = 'ABC'
COLUMNS_DATA = '123'
PLAYER_SYMBOLS = '.OX'

def is_game_over(gf):
    assert len(gf) > 0, "Поле должно иметь хотя бы одну строку"
    assert len(gf[0]) > 0, "Поле должно иметь хотя бы одну колонку"
    for row in gf:
        first = row[0]
        if first != 0:
            for cell in row[1:]:
                if cell != first:
                    break
            else:
                return True, first

    for j in range(len(gf[0])):
        first = gf[0][j]
        if first != 0:
            for i in range(1, len(gf)):
                if gf[i][j] != first:
                    break
            else:
                return True, first

    assert len(gf) == len(gf[0])
    diag = gf[0][0]
    if diag != 0:
        for i in range(len(gf)):
            if gf[i][i] != diag:
                break
        else:
            return True, diag

    inv_diag = gf[0][len(gf) - 1]
    if inv_diag != 0:
        for i in range(len(gf)):
            if gf[i][len(gf) - i - 1] != inv_diag:
                break
        else:
            return True, inv_diag

    return is_drow(gf), 0

def is_drow(gf):
    for row in gf:
        for cell in row:
            if cell == 0:
                return False
    return True

def print_game_field(gf):
    for row in gf:
        for cell in row:
            print(PLAYER_SYMBOLS[cell], end=" ")
        print()

def random_player(gf, player):
    row_index = list(range(len(gf)))
    random.shuffle(row_index)
    for i in row_index:
        row = gf[i]
        empty_cells = []
        for j, cell in enumerate(row):
            if cell == 0:
                empty_cells.append(j)

        if len(empty_cells) > 0:
            player_row = i
            player_column = random.choice(empty_cells)
            return player_row, player_column


def input_player(gf, player):
    while True:
        print_game_field(gf)

        player_input = input(f"Игрок №{player}({PLAYER_SYMBOLS[player]}), введите позицию: ")
        if len(player_input) != 2:
            print("Введено неверное количество символов. Формат: A1.")
            continue
        player_row, player_column = player_input

        player_row = ROW_DATA.find(player_row)
        if player_row == -1:
            print("Введен неверный номер строки. Укажите букву:", ','.join(ROW_DATA))
            continue
        player_column = COLUMNS_DATA.find(player_column)
        if player_column == -1:
            print("Введен неверный номер колонки. Укажите цифру:", ','.join(COLUMNS_DATA))
            continue
        if gf[player_row][player_column] > 0:
            print("Эта ячейка уже занята, выберите другую.")
            continue

        return player_row, player_column

game_field = []
for _ in range(3):
    temp = []
    for _ in range(3):
        temp.append(0)
    game_field.append(temp)

current_player = 1
game_over, get_player_win = False, 0
game_players = [None, input_player, random_player]


while not game_over:
    player_function = game_players[current_player]
    row_index, column_index = player_function(game_field, current_player)
    game_field[row_index][column_index] = current_player

    game_over, get_player_win = is_game_over(game_field)

    if current_player == 1:
        current_player = 2
    elif current_player == 2:
        current_player = 1
    else:
        print("Неверный номер игрока")
        exit(1)


print_game_field(game_field)
if get_player_win != 0:
    print(f"Игрок №{get_player_win} выиграл!")
else:
    print("Победила дружба.")