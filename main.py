from pieces import Rook, Pawn, Knight, Bishop, Queen
import board
import game

def cell_translation(cells):
    '''Функция переводит координаты введенных клеток в формат, понятный программе'''
    cols = 'abcdefgh'
    from_c, to_c = cells.strip().split('-')
    from_row, from_col, to_row, to_col = int(from_c[1]) - 1, cols.index(from_c[0]), int(to_c[1]) - 1, cols.index(to_c[0])
    return (from_row, from_col, to_row, to_col)

print(cell_translation('d2-d4'))

def main():
    current_board = board.create_board()
    current_board = board.fill_board(current_board)
    current_game = game.Game(current_board, 'white')
    board.output_board(current_game.board)
    print(f'Ходят {'белые' if current_game.current_turn == 'white' else 'черные'}')
    while True:
        move = input('Введите свой следующий ход в формате e4-e5')
        try:
            move_coordinates = cell_translation(move)
        except:
            print('Неверный формат записи хода')
            continue
        current_game.make_move(*move_coordinates)
        board.output_board(current_game.board)
        print(f'Ходят {current_game.current_turn}')

if __name__ == '__main__':
    main()