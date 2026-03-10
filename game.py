# game.py - Core Logic
class QueensGame:
    def __init__(self, size, regions):
        self.size = size
        self.regions = regions  # A 2D array where each cell has a region ID
        self.board = [[0 for _ in range(size)] for _ in range(size)]
        self.queens = []

    def is_valid_move(self, row, col):
        region_id = self.regions[row][col]

        for q_row, q_col in self.queens:
            # 1. Check Row and Column
            if q_row == row or q_col == col:
                return False, "Row or Column already has a Queen!"

            # 2. Check Color Region
            if self.regions[q_row][q_col] == region_id:
                return False, "This color region already has a Queen!"

            # 3. Check Adjacency (3x3 area)
            if abs(q_row - row) <= 1 and abs(q_col - col) <= 1:
                return False, "Queens cannot touch each other!"

        return True, "Valid Move!"

    def place_queen(self, row, col):
        valid, message = self.is_valid_move(row, col)
        if valid:
            self.queens.append((row, col))
            self.board[row][col] = 1
            print(f"Queen placed at ({row}, {col})")
        else:
            print(f"Invalid: {message}")