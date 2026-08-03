class Piece:
    def __init__(self, color, row, col):
        self.color = color
        self.row = row
        self.col = col

    def get_moves(self, board):
        '''return all possible moves'''
        return []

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
        setattr(self, 'symbol', 'R' if color == 'white' else 'r')

    def get_moves(self, board):
        moves = []
        for col in range(8):
            if col != self.col:
                moves.append((self.row, col))
        for row in range(8):
            if row != self.row:
                moves.append((row, self.col))

        return moves

class Pawn(Piece):
    def __init__(self, color, row, col):
        super().__init__(color, row, col)
        setattr(self, 'symbol', 'P' if color == 'white' else 'p')

    def get_moves(self, board):
        #логику взятия,взятия на проходе, превращения в фигуру на конце доски сделаю после базовой реализации всех фигур
        row = self.row
        col = self.col
        if color == 'white':
            if board[row + 1][col] is not None:
                return []
            elif row == 1 and board[row + 2][col] is None:
                return [[row + 1, col], [row + 2, col]]
            else:
                return [[row + 1, col]]
        else:
            if board[row - 1][col] is not None:
                return []
            elif row == 6 and board[row - 2][col] is None:
                return [[row - 1, col], [row - 2, col]]
            else:
                return [[row - 1, col]]






