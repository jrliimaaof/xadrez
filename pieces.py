class Piece:
    def __init__(self, color):
        self.color = color

    def symbol(self):
        return " ? "

    def valid_move(self, sr, sc, er, ec, grid):
        return False

class Pawn(Piece):
    def symbol(self):
        return " ♙ " if self.color == 'white' else " ♟ "

    def valid_move(self, sr, sc, er, ec, grid):
        direction = -1 if self.color == 'white' else 1
        if sc == ec and grid[er][ec] is None:
            return er == sr + direction
        if abs(sc - ec) == 1 and er == sr + direction and grid[er][ec] and grid[er][ec].color != self.color:
            return True
        return False

class Rook(Piece):
    def symbol(self):
        return " ♖ " if self.color == 'white' else " ♜ "

    def valid_move(self, sr, sc, er, ec, grid):
        if sr != er and sc != ec:
            return False
        step_r = (er - sr) and (1 if er > sr else -1)
        step_c = (ec - sc) and (1 if ec > sc else -1)
        r, c = sr + step_r, sc + step_c
        while (r, c) != (er, ec):
            if grid[r][c]: return False
            r += step_r if sr != er else 0
            c += step_c if sc != ec else 0
        return True

class Bishop(Piece):
    def symbol(self):
        return " ♗ " if self.color == 'white' else " ♝ "

    def valid_move(self, sr, sc, er, ec, grid):
        if abs(sr - er) != abs(sc - ec):
            return False
        step_r = 1 if er > sr else -1
        step_c = 1 if ec > sc else -1
        r, c = sr + step_r, sc + step_c
        while (r, c) != (er, ec):
            if grid[r][c]: return False
            r += step_r
            c += step_c
        return True

class Knight(Piece):
    def symbol(self):
        return " ♘ " if self.color == 'white' else " ♞ "

    def valid_move(self, sr, sc, er, ec, grid):
        return (abs(sr - er), abs(sc - ec)) in [(1,2), (2,1)]

class Queen(Piece):
    def symbol(self):
        return " ♕ " if self.color == 'white' else " ♛ "

    def valid_move(self, sr, sc, er, ec, grid):
        if sr == er or sc == ec:
            return Rook(self.color).valid_move(sr, sc, er, ec, grid)
        if abs(sr - er) == abs(sc - ec):
            return Bishop(self.color).valid_move(sr, sc, er, ec, grid)
        return False

class King(Piece):
    def symbol(self):
        return " ♔ " if self.color == 'white' else " ♚ "

    def valid_move(self, sr, sc, er, ec, grid):
        return abs(sr - er) <= 1 and abs(sc - ec) <= 1
