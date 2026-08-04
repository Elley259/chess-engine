from pieces import Rook, Pawn, Knight, Bishop, Queen
from board import create_board, fill_board, output_board

board = create_board()

board = fill_board(board)

output_board(board)
