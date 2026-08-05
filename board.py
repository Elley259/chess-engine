from pieces import Rook, Pawn, Knight, Bishop, Queen, King

def create_board():
    #create empty board
    board = []
    alph = 'ABCDEFGH'
    for row in range(8):
        line = []
        for col in range(8):
            line.append(None)
        board.append(line)

    return board

def fill_board(board):
    #add pawns
    for col in range(8):
        board[1][col] = Pawn('white', 1, col)
        board[6][col] = Pawn('black', 6, col)

    #add knights
    board[7][6] = Knight('black', 7, 6)
    board[7][1] = Knight('black', 7, 1)
    board[0][6] = Knight('white', 0, 6)
    board[0][1] = Knight('white', 0, 1)

    # add bishops
    board[7][5] = Bishop('black', 7, 5)
    board[7][2] = Bishop('black', 7, 2)
    board[0][5] = Bishop('white', 0, 5)
    board[0][2] = Bishop('white', 0, 2)

    #add rooks
    board[7][7] = Rook('black', 7, 7)
    board[7][0] = Rook('black', 7, 0)
    board[0][7] = Rook('white', 0, 7)
    board[0][0] = Rook('white', 0, 0)

    #add queens
    board[0][3] = Queen('white', 0, 3)
    board[7][3] = Queen('black', 7, 3)

    #add kings
    board[0][4] = King('white', 0, 4)
    board[7][4] = King('black', 7, 4)

    return board

def output_board(board):

    BG_WHITE = '\033[48;5;246m'
    BG_BLACK = '\033[48;5;236m'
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