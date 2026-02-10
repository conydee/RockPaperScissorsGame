import tkinter as tk
import random


class RockPaperScissorsGame(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Rock Paper Scissors")
        self.geometry("700x350")
        self.player_score = 0
        self.computer_score = 0

        top_frame = tk.Frame(self)
        top_frame.pack(pady=10)

        self.title_label = tk.Label(top_frame,
                                    text="Rock Paper Scissors",
                                    font=("Arial", 18, "bold")
                                    )
        self.title_label.grid(row=0, column=1)

        self.score_label1 = tk.Label(top_frame,
                                    text="Player: 0",
                                    font=("Arial", 12))

        self.score_label1.grid(row=0, column=0, sticky="e", padx=60)

        self.score_label2 = tk.Label(top_frame,
                                     text="Computer: 0",
                                     font=("Arial", 12))

        self.score_label2.grid(row=0, column=2, sticky="w", padx=60)

        self.player_choice_label = tk.Label(
                                            self,
                                            text="Your choice: ",
                                            font=("Arial", 12))

        self.player_choice_label.pack(pady=20)

        self.computer_choice_label = tk.Label(self,
                                              text="Computer choice: ",
                                              font=("Arial", 12))

        self.computer_choice_label.pack()

        self.result_label = tk.Label(self,
                                     text="",
                                     font=("Arial", 14, "bold"))

        self.result_label.pack(pady=10)



        button_frame = tk.Frame(self)
        button_frame.pack(pady=10)

        self.rock = tk.Button(button_frame,
                    text="Rock",
                    width=10,
                    command=self.rock,
                    bg="light green"

                  )
        self.rock.grid(row=0, column=0, padx=5)

        self.paper = tk.Button(button_frame,
                               text="Paper",
                               width=10,
                               command=self.paper,
                               bg="light green")
        self.paper.grid(row=0, column=1, padx=5)

        self.scissors = tk.Button(button_frame,
                                  text="Scissors",
                                  width=10,
                                  command=self.scissors,
                                  bg="light green")
        self.scissors.grid(row=0, column=2, padx=5)

        self.reset = tk.Button(self,
                               text="Reset Scores",
                               width=15,
                               command=self.reset_game,
                               bg="light green")
        self.reset.pack(pady=15)

    # commands

    def rock(self):
        computer_choice = random.choice(["Rock", "Paper", "Scissors"])

        self.player_choice_label.config(
            text=f"Your choice: Rock"
        )
        self.computer_choice_label.config(
            text=f"Computer choice: {computer_choice}"
        )

        if "Rock" == computer_choice:
            result = "It's a Tie!"
        elif computer_choice == "Scissors":
            result = "You Win!"
            self.player_score += 1
        else:
            result = "Computer Wins!"
            self.computer_score += 1

        self.result_label.config(text=result)
        self.update_score()

    def paper(self):
        computer_choice = random.choice(["Rock", "Paper", "Scissors"])

        self.player_choice_label.config(
            text=f"Your choice: Paper"
        )
        self.computer_choice_label.config(
            text=f"Computer choice: {computer_choice}"
        )

        if "Paper" == computer_choice:
            result = "It's a Tie!"
        elif computer_choice == "Rock":
            result = "You Win!"
            self.player_score += 1
        else:
            result = "Computer Wins!"
            self.computer_score += 1

        self.result_label.config(text=result)
        self.update_score()

    def scissors(self):
        computer_choice = random.choice(["Rock", "Paper", "Scissors"])

        self.player_choice_label.config(
            text=f"Your choice: Scissors"
        )
        self.computer_choice_label.config(
            text=f"Computer choice: {computer_choice}"
        )
        if "Scissors" == computer_choice:
            result = "It's a Tie!"
        elif computer_choice == "Paper":
            result = "You Win!"
            self.player_score += 1
        else:
            result = "Computer Wins!"
            self.computer_score += 1

        self.result_label.config(text=result)
        self.update_score()

    def update_score(self):
        self.score_label1.config(
            text=f"Player: {self.player_score}"
        )
        self.score_label2.config(
            text=f"Computer: {self.computer_score}"
        )
    def reset_game(self):
        self.player_score = 0
        self.computer_score = 0
        self.player_choice_label.config(text="Your choice: ")
        self.computer_choice_label.config(text="Computer choice: ")
        self.result_label.config(text="")
        self.update_score()






root = RockPaperScissorsGame()
root.mainloop()