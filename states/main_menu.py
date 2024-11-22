'''
File name: main_menu.py
Author: Archie Calvert
Date: 2024-11-20
Description:
    This file allows for an object (Main Menu) to be created, and
    will allow for the user to navigate the game.
'''

from tkinter import Button
from PIL import Image, ImageTk
import random


class MainMenu:
    '''
    Will create a page for navigating the game, which are:
        - Load Save
        - Start Game
        - Leaderboard
        - Bindings
        - How To
    '''
    STAR_COUNT = 50

    def start_game(self, *args):
        '''
        This function handles the state swap between the main menu
        and the main game.
        '''
        from states.difficulty import DifficultyMenu
        self.remove_assets()
        DifficultyMenu(self.window, self.canvas)

    def open_leaderboard(self, *args):
        '''This function opens the leaderboard state and clears the screen'''
        from states.leaderboard import Leaderboard
        self.remove_assets()
        Leaderboard(self.window, self.canvas)

    def open_bindings(self, *args):
        '''This function opens the binding menu and clears the screen'''
        self.remove_assets()
        from states.bindings import BindingsMenu
        BindingsMenu(self.window, self.canvas)

    def open_how_to(self, *args):
        '''This function opens the "how to" menu and clears the screen'''
        self.remove_assets()
        from states.how_to import HowToMenu
        HowToMenu(self.window, self.canvas)

    def open_save_menu(self):
        self.remove_assets()
        from states.load_save import LoadSaveMenu
        LoadSaveMenu(self.window, self.canvas)

    def load_save(self, *args):
        '''This function loads a save game from "data/save.txt"'''
        try:
            save_file = open("data/save.txt")
            data = []
            for line in save_file:
                data.append(line)
            save_file.close()
            data = data[0].split(",")
            self.remove_assets()
            from states.main_game import MainGame
            MainGame(self.window,
                     self.canvas,
                     int(data[0]),
                     int(data[1]),
                     int(data[2]))
        except Exception:
            print("Error loading save - No save file found.")

    def remove_assets(self):
        '''
        This function removes all the buttons and assets from the canvas to
        allow for the state of the game to be changed.
        '''
        self.start_button.destroy()
        self.how_to_button.destroy()
        self.bindings_button.destroy()
        self.leaderboard_button.destroy()
        self.load_save_button.destroy()
        self.canvas.delete("all")

    def __init__(self, window, canvas):
        '''
        The constructor for the MainMenu object.

        Args:
            window (object): the main tkinter window
            canvas (object): the main tkinter canvas where the main menu will
                             be drawn
        '''
        # Button Font - Unispace 36px
        # Creates the logo image of size 487x300, and places it in
        # image1 on the canvas

        # Makes use of the PIL to resize the image
        self.canvas = canvas
        self.window = window
        for _ in range(self.STAR_COUNT):
            x = random.randint(0, self.canvas.winfo_reqwidth())
            y = random.randint(0, self.canvas.winfo_reqheight())
            # creates a white oval as a star, and then places it at a random
            # position (x,y)
            self.canvas.create_oval(x,
                                    y,
                                    x + 5,
                                    y + 5,
                                    fill="white")

        logo_img = ImageTk.PhotoImage(Image.open("assets/logo.png"))
        canvas.create_image(canvas.winfo_reqwidth()/2,
                            200,
                            image=logo_img,
                            anchor="center")
        canvas.image1 = logo_img

        # Makes use of the PIL to resize the image, and binds left click of
        # the mouse to call "start_game()"
        self.start_button = Button(self.canvas,
                                   image=self.window.start_btn,
                                   anchor="center",
                                   command=self.start_game,
                                   borderwidth=0)
        self.start_button.place(x=self.canvas.winfo_reqwidth()/2 - 125, y=400)

        # Leaderboard button variables
        self.leaderboard_button = Button(self.canvas,
                                         image=self.window.leaderboard_btn_img,
                                         borderwidth=0,
                                         command=self.open_leaderboard)
        self.leaderboard_button.place(x=self.canvas.winfo_reqwidth()/2 + 25,
                                      y=550)

        # bindings menu button variables
        self.bindings_button = Button(self.canvas,
                                      image=self.window.bindings_btn,
                                      borderwidth=0,
                                      command=self.open_bindings)
        self.bindings_button.place(x=self.canvas.winfo_reqwidth()/2 + 200,
                                   y=550)

        # how to menu button variables
        self.how_to_button = Button(self.canvas,
                                    image=self.window.how_to_btn,
                                    borderwidth=0,
                                    command=self.open_how_to)
        self.how_to_button.place(x=self.canvas.winfo_reqwidth()/2 - 150, y=550)

        # load game variables
        self.load_save_button = Button(self.canvas,
                                       image=self.window.load_save_btn_img,
                                       borderwidth=0,
                                       command=self.open_save_menu)
        self.load_save_button.place(x=self.canvas.winfo_reqwidth()/2 - 325,
                                    y=550)
