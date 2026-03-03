# entrypoint
from pieces import Pawn

def main():
    pawn = Pawn("Black", 1)
    pawn.move()
    print(pawn)

main()