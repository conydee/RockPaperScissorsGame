import tkinter as tk
import random


class RockPaperScissorsGame(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Rock Paper Scissors")
        self.geometry("700x550")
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
                  )
        self.rock.grid(row=0, column=0, padx=5)

        self.paper = tk.Button(button_frame,
                               text="Paper",
                               width=10)
        self.paper.grid(row=0, column=1, padx=5)

        self.scissors = tk.Button(button_frame,
                                  text="Scissors",
                                  width=10)
        self.scissors.grid(row=0, column=2, padx=5)

        self.reset = tk.Button(self,
                               text="Reset Scores",
                               width=15)
        self.reset.pack(pady=15)



root = RockPaperScissorsGame()
root.mainloop()