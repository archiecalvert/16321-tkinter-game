'''
File name: game_over.py
Author: Archie Calvert
Date: 2024-11-20
Description:
    This menu appears when the player has died, and has
    run out of lives completely.
    It will then also prompt the user to enter their name
    so it can be added to the leaderboard.
'''

from tkinter import Entry, Label, Button


class GameOverMenu:
    '''
    Allows for the user to submit their game progress to the
    leaderboard, but is optional (ie. if they dont enter their name,
    the game won't be recorded)
    '''
    def return_to_menu(self):
        '''
        Writes the necessary data to the leaderboard and remove the
        assets from the screen.
        '''
        self.write_data()
        # Imported here to stop circular import error
        from states.main_menu import MainMenu
        self.remove_assets()
        MainMenu(self.window, self.canvas)

    def return_to_leaderboard(self):
        '''
        Loads in the leaderboard and submits the players progress
        '''
        self.write_data()
        from states.leaderboard import Leaderboard
        self.remove_assets()
        Leaderboard(self.window, self.canvas)

    def write_data(self):
        '''
        Writes the users data to the "leaderboard.txt data file if
        the name is entered
        '''
        if (self.name_input.get() == ""):
            return
        leaderboard_file = open("data/leaderboard.txt", "a")
        leaderboard_file.write(
            f"{self.name_input.get()}, {self.level}, {self.score}\n")
        leaderboard_file.close()
        print("Written to file")

    def remove_assets(self):
        '''Removes all assets from the canvas'''
        self.name_input.destroy()
        self.name_title.destroy()
        self.continue_button.destroy()
        self.canvas.delete("all")

    def __init__(self, window, canvas, score, level):
        '''
        Constructor for the GameOver object
        Args:
            window (object): the main tkinter window object
            canvas (object): the main tkinter canvas object
            score (int): the players score when they died
            level (int): the players level when they died
        '''
        self.canvas = canvas
        self.window = window
        self.score = score
        self.level = level
        self.name = ""
        self.name_input = Entry(canvas,
                                textvariable=self.name,
                                bg="#202020",
                                fg="white",
                                font=("Arial", 30, "bold"),
                                borderwidth=0,
                                width=10)
        self.name_title = Label(canvas,
                                text="Enter Your Name",
                                fg="white",
                                bg="black",
                                borderwidth=0,
                                font=("Arial", 30, "bold"))
        self.name_title.place(x=self.canvas.winfo_reqwidth()/2 - 13,
                              y=150,
                              anchor="center")
        self.name_input.place(x=self.canvas.winfo_reqwidth()/2 - 117,
                              y=200)
        self.continue_button = Button(canvas,
                                      image=self.window.continue_btn_img,
                                      command=self.return_to_leaderboard)
        self.continue_button.place(x=self.canvas.winfo_reqwidth()/2 - 125,
                                   y=400)
