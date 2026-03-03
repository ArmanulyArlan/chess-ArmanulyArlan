from pieces import Rook, Knight, Bishop, Queen, King, Pawn

class Board:
    def __init__(self):
        self.squares = {
            f"{chr(col)}{row}": None
            for col in range(ord('a'), ord('i'))
            for row in range(1, 9)
        }

    def setup_board(self):
        self.squares['a1'] = Rook('BLACK', 1)
        self.squares['b1'] = Knight('BLACK', 1)
        self.squares['c1'] = Bishop('BLACK', 1)
        self.squares['d1'] = Queen('BLACK', 1)
        self.squares['e1'] = King('BLACK', 1)
        self.squares['f1'] = Bishop('BLACK', 2)
        self.squares['g1'] = Knight('BLACK', 2)
        self.squares['h1'] = Rook('BLACK', 2)

        black_pawns = {
            f"{chr(col)}2": Pawn('BLACK', idx)
            for idx, col in enumerate(range(ord('a'), ord('h') + 1), start=1)
        }
        self.squares.update(black_pawns)

        self.squares['a8'] = Rook('WHITE', 1)
        self.squares['b8'] = Knight('WHITE', 1)
        self.squares['c8'] = Bishop('WHITE', 1)
        self.squares['d8'] = Queen('WHITE', 1)
        self.squares['e8'] = King('WHITE', 1)
        self.squares['f8'] = Bishop('WHITE', 2)
        self.squares['g8'] = Knight('WHITE', 2)
        self.squares['h8'] = Rook('WHITE', 2)

        white_pawns = {
            f"{chr(col)}7": Pawn('WHITE', idx)
            for idx, col in enumerate(range(ord('a'), ord('h') + 1), start=1)
        }
        self.squares.update(white_pawns)

    def print_board(self):
        for row in range(1, 9):
            row_pieces = [
                self.squares[f"{chr(col)}{row}"]
                for col in range(ord('a'), ord('h') + 1)
            ]
            print(row_pieces)

    def get_piece(self, square: str):
        return self.squares.get(square)
    
    def is_square_empty(self, square: str) -> bool:
        return self.squares.get(square) is None
    
    def find_piece(self, symbol: str, identifier: int, color: str):
        for sq, piece in self.squares.items():
            if piece is None:
                continue
            if (
                piece.symbol == symbol
                and piece.identifier == identifier
                and piece.color == color
            ):
                return piece
        return None
    
    def kill_piece(self, square: str):
        piece = self.get_piece(square)
        if piece:
            piece.die()
            self.squares[square] = None