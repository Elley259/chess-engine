import unittest
from pieces import Bishop, Knight, Pawn, Rook, Queen, King
from board import create_board

class KnightTestCase(unittest.TestCase):
    def test_knight_center(self):
        #test on empty board
        board = create_board()
        knight = Knight('black', 4, 4)
        moves = knight.get_moves(board)
        real_moves = [[2, 3], [3, 2], [2, 5], [5, 2], [6, 3], [3, 6], [6, 5], [5, 6]]
        self.assertEqual(sorted(moves), sorted(real_moves))

    def test_knight_corner(self):
        #test on empty board
        board = create_board()
        knight = Knight('black', 0, 0)
        moves = knight.get_moves(board)
        real_moves = [[1, 2], [2, 1]]
        self.assertEqual(sorted(moves), sorted(real_moves))

    def test_knight_with_pieces(self):
        # test on filled board
        board = create_board()
        knight = Knight('black', 0, 3)
        board[1][1] = Pawn('white', 1, 1)
        board[1][5] = Pawn('black', 1, 5)
        moves = knight.get_moves(board)
        real_moves = [[2, 2], [2, 4], [1, 1]]
        self.assertEqual(sorted(moves), sorted(real_moves))

class BishopTestCase(unittest.TestCase):
    def test_bishop_center(self):
        #test on empty board
        board = create_board()
        bishop = Bishop('black', 4, 4)
        moves = bishop.get_moves(board)
        real_moves = [[1, 7], [2, 6], [3, 5], [5, 3], [6, 2], [7, 1], [0, 0], [1, 1], [2, 2], [3, 3], [5, 5], [6, 6], [7, 7]]
        self.assertEqual(sorted(moves), sorted(real_moves))

    def test_bishop_corner(self):
        #test on empty board
        board = create_board()
        bishop = Bishop('black', 0, 0)
        moves = bishop.get_moves(board)
        real_moves = [[1, 1], [2, 2], [3, 3], [4, 4], [5, 5], [6, 6], [7, 7]]
        self.assertEqual(sorted(moves), sorted(real_moves))

    def test_bishop_with_pieces(self):
        # test on filled board
        board = create_board()
        bishop = Bishop('black', 0, 3)
        board[3][6] = Pawn('white', 3, 6)
        board[2][1] = Pawn('black', 2, 1)
        moves = bishop.get_moves(board)
        real_moves = [[1, 2], [1, 4], [2, 5], [3, 6]]
        self.assertEqual(sorted(moves), sorted(real_moves))

class RookTestCase(unittest.TestCase):
    def test_rook_center(self):
        #test on empty board
        board = create_board()
        rook = Rook('black', 4, 4)
        moves = rook.get_moves(board)
        real_moves = [[7, 4], [6, 4], [5, 4], [3, 4], [2, 4], [1, 4], [0, 4], [4, 0], [4, 1], [4, 2], [4, 3], [4, 5], [4, 6], [4, 7]]
        self.assertEqual(sorted(moves), sorted(real_moves))

    def test_rook_corner(self):
        #test on empty board
        board = create_board()
        rook = Rook('black', 0, 0)
        moves = rook.get_moves(board)
        real_moves = [[0, 1], [0, 2], [0, 3], [0, 4], [0, 5], [0, 6], [0, 7], [1, 0], [2, 0], [3, 0], [4, 0], [5, 0], [6, 0], [7, 0]]
        self.assertEqual(sorted(moves), sorted(real_moves))

    def test_rook_with_pieces(self):
        # test on filled board
        board = create_board()
        rook = Rook('black', 0, 4)
        board[4][4] = Pawn('white', 4, 4)
        board[0][1] = Pawn('black', 0, 1)
        moves = rook.get_moves(board)
        real_moves = [[0, 2], [0, 3], [0, 5], [0, 6], [0, 7], [1, 4], [2, 4], [3, 4], [4, 4]]
        self.assertEqual(sorted(moves), sorted(real_moves))

class QueenTestCase(unittest.TestCase):
    def test_queen_center(self):
        #test on empty board
        board = create_board()
        queen = Queen('black', 4, 4)
        moves = queen.get_moves(board)
        real_moves = [[1, 7], [2, 6], [3, 5], [5, 3], [6, 2], [7, 1], [0, 0], [1, 1], [2, 2], [3, 3], [5, 5], [6, 6], [7, 7], [7, 4], [6, 4], [5, 4], [3, 4], [2, 4], [1, 4], [0, 4], [4, 0], [4, 1], [4, 2], [4, 3], [4, 5], [4, 6], [4, 7]]
        self.assertEqual(sorted(moves), sorted(real_moves))

    def test_queen_corner(self):
        #test on empty board
        board = create_board()
        queen = Queen('black', 0, 0)
        moves = queen.get_moves(board)
        real_moves = [[1, 1], [2, 2], [3, 3], [4, 4], [5, 5], [6, 6], [7, 7], [0, 1], [0, 2], [0, 3], [0, 4], [0, 5], [0, 6], [0, 7], [1, 0], [2, 0], [3, 0], [4, 0], [5, 0], [6, 0], [7, 0]]
        self.assertEqual(sorted(moves), sorted(real_moves))

    def test_queen_with_pieces(self):
        # test on filled board
        board = create_board()
        queen = Queen('black', 0, 3)
        board[3][6] = Pawn('white', 3, 6)
        board[2][1] = Pawn('black', 2, 1)
        board[1][3] = Pawn('white', 1, 3)
        board[0][5] = Pawn('black', 0, 5)
        moves = queen.get_moves(board)
        real_moves = [[0, 0], [0, 1], [0, 2], [0, 4], [1, 2], [1, 3], [1, 4], [2, 5], [3, 6]]
        self.assertEqual(sorted(moves), sorted(real_moves))

class KingTestCase(unittest.TestCase):
    def test_king_center(self):
        #test on empty board
        board = create_board()
        king = King('black', 4, 4)
        moves = king.get_moves(board)
        real_moves = [[3, 3], [3, 4], [3, 5], [4, 3], [4, 5], [5, 3], [5, 4], [5, 5]]
        self.assertEqual(sorted(moves), sorted(real_moves))

    def test_king_corner(self):
        #test on empty board
        board = create_board()
        king = King('black', 0, 0)
        moves = king.get_moves(board)
        real_moves = [[1, 1], [1, 0], [0, 1]]
        self.assertEqual(sorted(moves), sorted(real_moves))

    def test_king_with_pieces(self):
        # test on filled board
        board = create_board()
        king = King('black', 2, 2)
        board[3][3] = Pawn('white', 3, 3)
        board[2][1] = Pawn('black', 2, 1)
        board[1][2] = Pawn('white', 1, 2)
        board[1][3] = Pawn('black', 1, 3)
        moves = king.get_moves(board)
        real_moves = [[3, 1], [3, 2], [3, 3], [2, 3], [1, 1], [1, 2]]
        self.assertEqual(sorted(moves), sorted(real_moves))

class PawnTestCase(unittest.TestCase):
    def test_pawn_from_starting_position(self):
        #test on empty board
        board = create_board()
        black_pawn = Pawn('black', 6, 1)
        white_pawn = Pawn('white', 1, 1)
        moves = black_pawn.get_moves(board) + white_pawn.get_moves(board)
        real_moves = [[5, 1], [4, 1], [2, 1], [3, 1]]
        self.assertEqual(sorted(moves), sorted(real_moves))

    def test_pawn_center(self):
        #test on empty board
        board = create_board()
        black_pawn = Pawn('black', 4, 2)
        white_pawn = Pawn('white', 4, 5)
        moves = black_pawn.get_moves(board) + white_pawn.get_moves(board)
        real_moves = [[3, 2], [5, 5]]
        self.assertEqual(sorted(moves), sorted(real_moves))

    def test_pawn_with_pieces(self):
        # test on filled board
        board = create_board()
        black_pawn = Pawn('black', 5, 2)
        white_pawn = Pawn('white', 2, 5)
        board[4][1] = Pawn('white', 4, 1)
        board[4][2] = Pawn('white', 4, 2)
        board[3][4] = Pawn('white', 3, 4)
        board[4][3] = Pawn('black', 4, 3)
        board[3][5] = Pawn('black', 3, 5)
        board[3][6] = Pawn('black', 3, 6)
        moves = black_pawn.get_moves(board) + white_pawn.get_moves(board)
        real_moves = [[4, 1], [3, 6]]
        self.assertEqual(sorted(moves), sorted(real_moves))

if __name__ == '__main__':
    unittest.main()
