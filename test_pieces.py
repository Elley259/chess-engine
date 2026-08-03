import unittest
from pieces import Knight, Pawn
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


if __name__ == '__main__':
    unittest.main()
