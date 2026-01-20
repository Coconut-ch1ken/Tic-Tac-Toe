class TicTacToe:
    def __init__(self):
        self.reset()

    def reset(self):
        self.board = [""] * 9
        self.current_turn = "X"
        self.winner = None
        self.game_over = False
        self.winning_line = []

    def check_winner(self):
        # Winning combinations
        lines = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8), # Rows
            (0, 3, 6), (1, 4, 7), (2, 5, 8), # Cols
            (0, 4, 8), (2, 4, 6)             # Diagonals
        ]
        for a, b, c in lines:
            if self.board[a] and self.board[a] == self.board[b] == self.board[c]:
                self.winner = self.board[a]
                self.game_over = True
                self.winning_line = [a, b, c]
                return
        
        if "" not in self.board:
            self.game_over = True # Draw
            self.winner = "Draw"
            
    def move(self, index):
        if self.game_over or self.board[index]:
            return False
        
        self.board[index] = self.current_turn
        self.check_winner()
        
        if not self.game_over:
            self.current_turn = "O" if self.current_turn == "X" else "X"
        return True
