class Game:
    def __init__(self):
        self.turn = 'X'
        self.tie = False
        self.winner = None
        self.board = {
            'a1': None, 'b1': None, 'c1': None,
            'a2': None, 'b2': None, 'c2': None,
            'a3': None, 'b3': None, 'c3': None,
        }
        self.winning_combos = [
            ('a1', 'b1', 'c1'),
            ('a2', 'b2', 'c2'),
            ('a3', 'b3', 'c3'),
            ('a1', 'a2', 'a3'),
            ('b1', 'b2', 'b3'),
            ('c1', 'c2', 'c3'),
            ('a1', 'b2', 'c3'),
            ('c1', 'b2', 'a3'),
        ]

    # ---------- RENDERING ----------
    def print_board(self):
        b = self.board
        print(f"""
        A   B   C
    1)  {b['a1'] or ' '} | {b['b1'] or ' '} | {b['c1'] or ' '}
        ----------
    2)  {b['a2'] or ' '} | {b['b2'] or ' '} | {b['c2'] or ' '}
        ----------
    3)  {b['a3'] or ' '} | {b['b3'] or ' '} | {b['c3'] or ' '}
        """)

    def print_message(self):
        if self.tie:
            print("Tie game!")
        elif self.winner:
            print(f"{self.winner} wins the game!")
        else:
            print(f"It's player {self.turn}'s turn!")

    def render(self):
        self.print_board()
        self.print_message()

    # ---------- INPUT ----------
    def get_move(self):
        while True:
            move = input("Enter a valid move (example: A1): ").strip().lower()

            if move not in self.board:
                print("Invalid spot. Try A1, B2, C3, etc.")
                continue

            if self.board[move] is not None:
                print("That space is already taken! Pick another one.")
                continue

            self.board[move] = self.turn
            break

    # ---------- GAME LOGIC ----------
    def check_for_winner(self):
        for a, b, c in self.winning_combos:
            if (
                self.board[a] is not None and
                self.board[a] == self.board[b] == self.board[c]
            ):
                self.winner = self.board[a]
                return True
        return False

    def check_for_tie(self):
        board_full = all(space is not None for space in self.board.values())
        if board_full and not self.winner:
            self.tie = True
            return True
        return False

    def switch_turn(self):
        self.turn = 'O' if self.turn == 'X' else 'X'

    # ---------- MAIN GAME LOOP ----------
    def play_game(self):
        print("Welcome to Tic-Tac-Toe!")

        while not self.winner and not self.tie:
            self.render()
            self.get_move()
            self.check_for_winner()
            if not self.winner:
                self.check_for_tie()
            if not self.winner and not self.tie:
                self.switch_turn()
        self.render()


# Run the game
if __name__ == "__main__":
    game = Game()
    game.play_game()
