# entrypoint
# from pieces import Pawn

# def main():
#     pawn = Pawn("Black", 1)
#     pawn.move()
#     print(pawn)

# main()

# from board import Board


# def main():
#     board = Board()
#     board.setup_board()
#     board.print_board()

# main()

from board import Board

def main():
    board = Board()
    board.setup_board()
    board.print_board()

    print(board.get_piece("a1"))
    print(board.is_square_empty("a3"))

    rook = board.find_piece("R", 1, "BLACK")
    print("FOUND:", rook)

    board.kill_piece("a1")
    print(board.get_piece("a1"))

main()