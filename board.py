from pieces import *

class Board:
    def __init__(self):
        self.grid = self.create_board()

    def create_board(self):
        board = [[None]*8 for _ in range(8)]

        # Peças pretas
        board[0] = [Rook('black'), Knight('black'), Bishop('black'), Queen('black'), King('black'), Bishop('black'), Knight('black'), Rook('black')]
        board[1] = [Pawn('black') for _ in range(8)]

        # Peças brancas
        board[6] = [Pawn('white') for _ in range(8)]
        board[7] = [Rook('white'), Knight('white'), Bishop('white'), Queen('white'), King('white'), Bishop('white'), Knight('white'), Rook('white')]

        return board

    def display(self):
        print("    a  b  c  d  e  f  g  h")
        print("   -------------------------")
        for i, row in enumerate(self.grid):
            print(f"{8 - i} |", end="")
            for piece in row:
                if piece:
                    print(piece.symbol(), end="")
                else:
                    print(" . ", end="")
            print(f"| {8 - i}")
        print("   -------------------------")
        print("    a  b  c  d  e  f  g  h\n")

    def move_piece(self, start, end):
        try:
            start_col, start_row = ord(start[0]) - ord('a'), 8 - int(start[1])
            end_col, end_row = ord(end[0]) - ord('a'), 8 - int(end[1])
        except:
            return False

        if not (0 <= start_row < 8 and 0 <= start_col < 8 and 0 <= end_row < 8 and 0 <= end_col < 8):
            return False

        piece = self.grid[start_row][start_col]
        if not piece:
            print("Não há peça nessa posição.")
            return False

        if piece.valid_move(start_row, start_col, end_row, end_col, self.grid):
            self.grid[end_row][end_col] = piece
            self.grid[start_row][start_col] = None
            return True
        return False
