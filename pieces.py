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
    def move(self, movement:str):
        print(movement)

    @abstractmethod
    def die(self):
        self.is_alive = False

    def __str__(self):
        return f"{self.color} {self.name} {self.identifier}"
    
    def __repr__(self):
        return f"{self.color} {self.name} {self.identifier}"
    

class Pawn(BaseChessPiece):

    def __init__(self, color, identifier):
        super().__init__(color=color, name='Pawn', symbol="-", identifier=identifier)

    def move(self):
        movement = "Pawn moves forward 1 position"
        super().move(movement)

    def die(self):
        return super().die()
    
class Rook(BaseChessPiece):

    def __init__(self, color, identifier):
        super().__init__(color=color, name='Rook', symbol="R", identifier=identifier)

    def move(self):
        movement = "Rook moves in a straight line"
        super().move(movement)

    def die(self):
        return super().die()
    
class Bishop(BaseChessPiece):

    def __init__(self, color, identifier):
        super().__init__(color=color, name='Bishop', symbol="B", identifier=identifier)

    def move(self):
        movement = "Bishop moves diagonally"
        super().move(movement)

    def die(self):
        return super().die()
    
class Queen(BaseChessPiece):

    def __init__(self, color, identifier):
        super().__init__(color=color, name='Queen', symbol="Q", identifier=identifier)

    def move(self):
        movement = "Queen moves in both the bishop and rook directions"
        super().move(movement)

    def die(self):
        return super().die()
    
class King(BaseChessPiece):

    def __init__(self, color, identifier):
        super().__init__(color=color, name='King', symbol="K", identifier=identifier)

    def move(self):
        movement = "King moves in any direction 1 at a time"
        super().move(movement)

    def die(self):
        return super().die()
    
class Knight(BaseChessPiece):

    def __init__(self, color, identifier):
        super().__init__(color=color, name='Knight', symbol="N", identifier=identifier)

    def move(self):
        movement = "Knight moves in an L shape"
        super().move(movement)

    def die(self):
        return super().die()