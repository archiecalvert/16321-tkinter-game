from tkinter import Entry, Label, Button
class GameOverMenu:
    def write_data(self):
        '''Writes the users data to the "leaderboard.txt data file if the name is entered'''
        if(self.name_input.get() == ""): return
        leaderboard_file = open("data/leaderboard.txt", "a")
        leaderboard_file.write(f"{self.name_input.get()}, {self.level}, {self.score}\n")
        leaderboard_file.close()
        print("Written to file")
    def __init__(self, window, canvas, score, level):
        self.canvas = canvas
        self.window = window
        self.score = score
        self.level = level
        self.name = ""
        self.name_input = Entry(canvas,
                                textvariable=self.name,
                                bg="#202020",
                                fg = "white",
                                font=("Arial", 30, "bold"),
                                borderwidth=0,
                                width = 10
                                )
        self.name_title = Label(canvas,
                                text="Enter Your Name",
                                fg="white",
                                bg="black",
                                borderwidth=0,
                                font=("Arial", 30, "bold"))
        self.name_title.place(x=self.canvas.winfo_reqwidth()/2 - 13, y = 150, anchor="center")
        self.name_input.place(x=self.canvas.winfo_reqwidth()/2 - 117, y=200)
        self.continue_button = Button(canvas, image = self.window.continue_btn_img, command = self.write_data)
        self.continue_button.place(x=self.canvas.winfo_reqwidth()/2 - 125, y=400)
        pass