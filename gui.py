import tkinter as tk
from tkinter import messagebox
from game_logic import TicTacToe

class TicTacToeGUI:
    def __init__(self, root):
        self.game = TicTacToe()
        self.root = root
        self.root.title("Tic Tac Toe")
        self.buttons = []
        self.create_widgets()
        self.update_status()

    def create_widgets(self):
        self.status_label = tk.Label(self.root, text="Player X's Turn", font=('Arial', 20))
        self.status_label.pack(pady=10)

        self.board_frame = tk.Frame(self.root)
        self.board_frame.pack()

        for i in range(9):
            btn = tk.Button(self.board_frame, text="", font=('Arial', 40), width=3, height=1,
                            command=lambda i=i: self.on_click(i))
            btn.grid(row=i//3, column=i%3)
            self.buttons.append(btn)

        self.reset_btn = tk.Button(self.root, text="New Game", font=('Arial', 15), command=self.reset_game)
        self.reset_btn.pack(pady=20)

    def on_click(self, index):
        if self.game.move(index):
            self.update_board()
            if self.game.game_over:
                self.handle_game_over()
            else:
                self.update_status()

    def update_board(self):
        for i, mark in enumerate(self.game.board):
            self.buttons[i].config(text=mark, state="disabled" if mark else "normal")

    def update_status(self):
        self.status_label.config(text=f"Player {self.game.current_turn}'s Turn")

    def handle_game_over(self):
        if self.game.winner == "Draw":
            msg = "It's a Draw!"
        else:
            msg = f"Player {self.game.winner} Wins!"
        
        self.status_label.config(text=msg)
        messagebox.showinfo("Game Over", msg)
        self.reset_game()

    def reset_game(self):
        self.game.reset()
        for btn in self.buttons:
            btn.config(text="", state="normal")
        self.update_status()

if __name__ == "__main__":
    root = tk.Tk()
    gui = TicTacToeGUI(root)
    root.mainloop()
