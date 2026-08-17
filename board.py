from pieces import Rook, Pawn, Knight, Bishop, Queen, King

def create_board():
    '''Создает пустую доску'''
    board = []
    alph = 'ABCDEFGH'
    for row in range(8):
        line = []
        for col in range(8):
            line.append(None)
        board.append(line)

    return board

def fill_board(board):
    '''Заполняет доску фигурами'''

    #добавляет пешки
    for col in range(8):
        board[1][col] = Pawn('white', 1, col)
        board[6][col] = Pawn('black', 6, col)

    #добавляет коней
    board[7][6] = Knight('black', 7, 6)
    board[7][1] = Knight('black', 7, 1)
    board[0][6] = Knight('white', 0, 6)
    board[0][1] = Knight('white', 0, 1)

    #добавляет слонов
    board[7][5] = Bishop('black', 7, 5)
    board[7][2] = Bishop('black', 7, 2)
    board[0][5] = Bishop('white', 0, 5)
    board[0][2] = Bishop('white', 0, 2)

    #добавляет ладьи
    board[7][7] = Rook('black', 7, 7)
    board[7][0] = Rook('black', 7, 0)
    board[0][7] = Rook('white', 0, 7)
    board[0][0] = Rook('white', 0, 0)

    #добавляет ферзей
    board[0][3] = Queen('white', 0, 3)
    board[7][3] = Queen('black', 7, 3)

    #добавляет королей
    board[0][4] = King('white', 0, 4)
    board[7][4] = King('black', 7, 4)

    return board

def output_board(board):
    '''Красиво выводит доску'''

    BG_WHITE = '\033[48;5;246m'
    BG_BLACK = '\033[48;5;236m'
    RESET = '\033[0m'

    pretty_board = []
    letters_line = ['   a ', ' b ', ' c ', ' d ', ' e ', ' f ', ' g ', ' h ']
    pretty_board.append(''.join(letters_line))
    for row in range(8):
        line = [''] * 9
        line[0] = row
        for col in range(8):
            cell = board[row][col]
            #replace the cells with shapes with their symbols
            #and set the color for the other cells
            if cell is not None:
                line[col] = ' ' + cell.symbol + ' '
            else:
                line[col] = '   '
            if (row + col) % 2 == 0:
                line[col] = f'{BG_BLACK}{line[col]}{RESET}'
            else:
                line[col] = f'{BG_WHITE}{line[col]}{RESET}'
        line = [str(row + 1) + ' '] + line + [' ' + str(row + 1)]
        pretty_board.append(''.join(line))
    pretty_board.append(''.join(letters_line))
    print(*pretty_board[::-1], sep = '\n')

def get_pieces_by_color(color, board):
    '''Возвращает все фигуры цвета color на доске board'''
    pieces = []
    for row in range(8):
        for col in range(8):
            cell = board[row][col]
            if cell is not None and cell.color == color:
                pieces.append(cell)
    return pieces

def is_square_attacked(row, col, by_color, board):
    '''Проверяет, могут ли фигуры цвета by_color атаковать поле board[row][col]'''
    pieces_by_color = get_pieces_by_color(by_color, board)
    for piece in pieces_by_color:
        possible_moves = piece.get_moves(board)
        if [row, col] in possible_moves:
            return True
    return False













