from abc import ABC, abstractmethod

class BaseChessPiece(ABC):
    def __init__(self, color, name, symbol:str, identifier):
        self.color = color
        self.name = name
        self.symbol = symbol
        self.identifier = identifier
        self.position = None
        self.is_alive = True
        self.board = None
    @abstractmethod
    def move(self):
        pass

    @abstractmethod
    def die(self):
        self.is_alive = False

    def __str__(self):
        return f"{self.color} {self.name} {self.identifier}"
    
    def __repr__(self):
        return f"{self.color} {self.name} {self.identifier}"
    

class Pawn(BaseChessPiece):

    def __init__(self, color, name, symbol, identifier, position):
        super().__init__(color=color, name='Pawn', symbol="-", identifier=identifier)

    def move(self):
        print("Pawn moves forward 1 position")

    def die(self):
        return super().die()
    
class Rook(BaseChessPiece):

    def __init__(self, color, name, symbol, identifier, position):
        super().__init__(color=color, name='Rook', symbol="R", identifier=identifier)

    def move(self):
        print("Rook moves in a straight line")

    def die(self):
        return super().die()
    
class Bishop(BaseChessPiece):

    def __init__(self, color, name, symbol, identifier, position):
        super().__init__(color=color, name='Bishop', symbol="B", identifier=identifier)

    def move(self):
        print("Bishop moves diagonally")

    def die(self):
        return super().die()
    
class Queen(BaseChessPiece):

    def __init__(self, color, name, symbol, identifier, position):
        super().__init__(color=color, name='Queen', symbol="Q", identifier=identifier)

    def move(self):
        print("Queen moves in both the bishop and rook directions")

    def die(self):
        return super().die()
    
class King(BaseChessPiece):

    def __init__(self, color, name, symbol, identifier, position):
        super().__init__(color=color, name='King', symbol="K", identifier=identifier)

    def move(self):
        print("King moves in any direction 1 at a time")

    def die(self):
        return super().die()
    
class Knight(BaseChessPiece):

    def __init__(self, color, name, symbol, identifier, position):
        super().__init__(color=color, name='Knight', symbol="N", identifier=identifier)

    def move(self):
        print("Knight moves in an L shape")

    def die(self):
        return super().die()