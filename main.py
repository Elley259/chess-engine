from pieces import Rook, Pawn, Knight
from board import create_board, fill_board, output_board

board = create_board()

board = fill_board(board)

output_board(board)

print(board[0][1].get_moves(board))
