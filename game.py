class Game:
    def __init__(self, board, current_turn):
        self.board = board
        self.current_turn  = current_turn

    def make_move(self, from_row, from_col, to_row, to_col):
        piece = self.board[from_row][from_col]
        if piece is None:
            raise TypeError('Некорректные данные')
        if [to_row, to_col] in piece.get_moves(self.board) and self.current_turn == piece.color:
            piece.row = to_row
            piece.col = to_col
            self.board[from_row][from_col] = None
            self.board[to_row][to_col] = piece
            self.current_turn = ['white', 'black'][1 - ['white', 'black'].index(self.current_turn)]
            return self.board
        raise TypeError('Некорректные данные')





