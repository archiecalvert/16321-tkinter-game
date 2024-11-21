'''
File name: difficulty.py
Author: Archie Calvert
Date: 2024-11-20
Description:
    This is a file that creates a "Difficulty" state that allows for
    the user to select how difficult they want their new game to be.

    It creates three buttons for selecting the difficulty level, and
    will create a new game object with the respective lives.

    This only makes up part of the games difficulty features, as the
    game will still get progressively harder the more you play
    regardless of the selected difficulty
'''

from tkinter import Button, Label


class DifficultyMenu:
    '''
    When a button is pressed, it will create a new instance of the
    MainGame class with the corresponding number of lives.
    '''
    def destroy(self):
        '''Removes the difficulty menu from the screen'''
        self.easy_button.destroy()
        self.medium_button.destroy()
        self.hard_button.destroy()
        self.info_text.destroy()

    def enter_game(self, difficulty):
        '''Starts the game with the selected difficulty level

        Args:
            difficulty (str): The selected difficulty level
                              ("easy", "medium", or "hard")
        '''
        # Imported here to stop circular import error
        self.destroy()
        from states.main_game import MainGame
        match difficulty:
            case "easy":
                MainGame(window=self.window,
                         canvas=self.canvas,
                         level=1,
                         current_score=0,
                         lives=3)
            case "medium":
                MainGame(window=self.window,
                         canvas=self.canvas,
                         level=1,
                         current_score=0,
                         lives=2)
            case "hard":
                MainGame(window=self.window,
                         canvas=self.canvas,
                         level=1,
                         current_score=0,
                         lives=1)

    def __init__(self, window, canvas):
        '''
        The constructor for the difficulty window

        Args:
            window (object): The main tkinter window object
            canvas (object): The main tkinter canvas object
        '''
        self.window = window
        self.canvas = canvas
        self.WINDOW_WIDTH = self.canvas.winfo_reqwidth()
        self.WINDOW_HEIGHT = self.canvas.winfo_reqheight()
        self.info_text = Label(canvas,
                               text=f"Select a difficulty level",
                               font=(("Arial", 20, "bold")),
                               fg="white",
                               bg="black",)
        self.info_text.place(x=self.WINDOW_WIDTH/2 - 150,
                             y=200)
        self.easy_button = Button(self.canvas,
                                  image=self.window.easy_btn_img,
                                  anchor="center",
                                  command=lambda: self.enter_game("easy"),
                                  borderwidth=0)
        self.easy_button.place(x=self.canvas.winfo_reqwidth()/2 - 212,
                               y=self.WINDOW_HEIGHT/2)
        self.medium_button = Button(self.canvas,
                                    image=self.window.medium_btn_img,
                                    anchor="center",
                                    command=lambda: self.enter_game("medium"),
                                    borderwidth=0)
        self.medium_button.place(x=self.canvas.winfo_reqwidth()/2 - 62,
                                 y=self.WINDOW_HEIGHT/2)
        self.hard_button = Button(self.canvas,
                                  image=self.window.hard_btn_img,
                                  anchor="center",
                                  command=lambda: self.enter_game("hard"),
                                  borderwidth=0)
        self.hard_button.place(x=self.canvas.winfo_reqwidth()/2 + 88,
                               y=self.WINDOW_HEIGHT/2)
