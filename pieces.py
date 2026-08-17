#from board import get_pieces_by_color

class Piece:
    def __init__(self, color, row, col):
        self.color = color
        self.row = row
        self.col = col

    def get_moves(self, board):
        '''return all possible moves'''
        return []

    def get_moves_in_direction(self, directions, board, limit=10):
        '''checks the movement of the piece across the board in the specified directions'''
        moves = []
        for dr, dc in directions:
            iterations = 0
            row = self.row + dr
            col = self.col + dc

            while 0 <= row <= 7 and 0 <= col <= 7 and iterations < limit:
                if board[row][col] is None:
                    moves.append([row, col])
                    iterations += 1
                else:
                    if board[row][col].color != self.color:
                        moves.append([row, col])
                        iterations += 1
                    break
                row += dr
                col += dc

        return moves

    '''@staticmethod
    def is_legal_move():'''

    @property
    def coordinates(self):
        '''getter for the coordinates of the shape'''
        return (self.row, self.col)

    @coordinates.setter
    def coordinates(self, new_coords):
        '''setter for the coordinates of the shape'''
        self.row, self.col = new_coords

class Rook(Piece):
    def __init__(self, color, row, col):
        super().__init__(color, row, col)
        self.symbol = 'R' if color == 'white' else 'r'

    def get_moves(self, board):
        moves = self.get_moves_in_direction(((1, 0), (0, 1), (-1, 0), (0, -1)), board)
        return moves

class Pawn(Piece):
    def __init__(self, color, row, col):
        super().__init__(color, row, col)
        self.symbol = 'P' if color == 'white' else 'p'

    def get_moves(self, board):
        #логику взятия на проходе, превращения в фигуру на конце доски сделаю после
        row = self.row
        col = self.col
        res = []

        if self.color == 'white':
            #проверка на возможность взятия
            if isinstance(board[row + 1][col + 1], Piece) and board[row + 1][col + 1].color == 'black':
                res.append([row + 1, col + 1])
            if isinstance(board[row + 1][col - 1], Piece) and board[row + 1][col - 1].color == 'black':
                res.append([row + 1, col - 1])

            #проверка ходов вперед
            if board[row + 1][col] is None:
                res.append([row + 1, col])
            if board[row + 1][col] is None and board[row + 2][col] is None and row == 1:
                res.append([row + 2, col])

        else:
            # проверка на возможность взятия
            if isinstance(board[row - 1][col - 1], Piece) and board[row - 1][col - 1].color == 'white':
                res.append([row - 1, col - 1])
            if isinstance(board[row - 1][col + 1], Piece) and board[row - 1][col + 1].color == 'white':
                res.append([row - 1, col + 1])

            # проверка ходов вперед
            if board[row - 1][col] is None:
                res.append([row - 1, col])
            if board[row - 1][col] is None and board[row - 2][col] is None and row == 6:
                res.append([row - 2, col])
        return res

class Knight(Piece):
    def __init__(self, color, row, col):
        super().__init__(color, row, col)
        self.symbol = 'N' if color == 'white' else 'n'

    def get_moves(self, board):
        row = self.row
        col = self.col
        moves = []
        position_changes = ((1, 2), (-1, 2), (1, -2), (-1, -2), (2, 1), (-2, 1), (2, -1), (-2, -1))
        for change in position_changes:
            new_row = row + change[0]
            new_col = col + change[1]
            if 0 <= new_row <= 7 and 0 <= new_col <= 7 and (board[new_row][new_col] is None or board[new_row][new_col].color != self.color):
                moves.append([new_row, new_col])
        return moves

class Bishop(Piece):
    def __init__(self, color, row, col):
        super().__init__(color, row, col)
        self.symbol = 'B' if color == 'white' else 'b'

    def get_moves(self, board):
        moves = self.get_moves_in_direction(((1, 1), (1, -1), (-1, 1), (-1, -1)), board)
        return moves

class Queen(Piece):
    def __init__(self, color, row, col):
        super().__init__(color, row, col)
        self.symbol = 'Q' if color == 'white' else 'q'

    def get_moves(self, board):
        moves = self.get_moves_in_direction(((1, 1), (1, -1), (-1, 1), (-1, -1), (1, 0), (0, 1), (-1, 0), (0, -1)), board)
        return moves

class King(Piece):
    def __init__(self, color, row, col):
        super().__init__(color, row, col)
        self.symbol = 'K' if color == 'white' else 'k'

    def get_moves(self, board):
        moves = self.get_moves_in_direction(((1, 1), (1, -1), (-1, 1), (-1, -1), (1, 0), (0, 1), (-1, 0), (0, -1)), board, 1)
        return moves








