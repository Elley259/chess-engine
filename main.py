from pieces import Rook, Pawn

def create_board():
    #create empty board
    board = []
    alph = 'ABCDEFGH'
    for row in range(8):
        line = []
        for col in range(8):
            line.append(None)
        board.append(line)

    #add rooks
    board[7][7] = Rook('black', 7, 7)
    board[7][0] = Rook('black', 7, 0)
    board[0][7] = Rook('white', 0, 7)
    board[0][0] = Rook('white', 0, 0)

    #add pawns
    for col in range(8):
        board[1][col] = Pawn('white', 1, col)
        board[6][col] = Pawn('black', 6, col)

    return board

def output_board(board):
    # Цвет фона
    BG_WHITE = '\033[48;5;246m'
    BG_BLACK = '\033[48;5;236m'

    # Сброс
    RESET = '\033[0m'

    pretty_board = []
    for row in range(8):
        line = [''] * 8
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
        pretty_board.append(''.join(line))
    print(*pretty_board[::-1], sep = '\n')

board = create_board()

output_board(board)


