'''
File name: main_game.py
Author: Archie Calvert
Date: 2024-11-20
Description:
    Allows for the user to enter their save name
'''
from tkinter import Entry, Button, Canvas
import tkinter


class SaveMenu:
    WIDTH = 1000
    HEIGHT = 500

    def write_save(self, name):
        '''
        Writes the save to the saves file
        '''
        try:
            if (name == ""):
                return False
            print(name)
            save_file = open(f"saves/{name}.txt", "w")
            save_file.write(f"{self.level}, {self.score}, {self.lives}")
            save_file.close()
            self.pause_window.destroy()
        except Exception:
            print("Error saving game")

    def __init__(self, window, level, score, lives):
        '''
        Constructor for the SaveMenu class

        Args:
            window (object): the main tkinter window
            level (int): the level the player is currently on
            score (int): the player's current score
            lives (int): the player's current lives
        '''
        self.level = level
        self.score = score
        self.lives = lives
        self.pause_window = tkinter.Toplevel(window)
        self.pause_window.geometry(f"{self.WIDTH}x{self.HEIGHT}")
        self.canvas = Canvas(self.pause_window,
                             width=self.WIDTH,
                             height=self.HEIGHT,
                             bg="black")
        self.save_name_entry = Entry(self.canvas,
                                     bg="#202020",
                                     fg="white",
                                     font=("Arial", 15, "bold"),
                                     borderwidth=0,
                                     width=25)
        self.save_name_entry.place(x=self.canvas.winfo_reqwidth() / 2 - 125,
                                   y=100)
        self.submit_button = Button(
            self.canvas,
            image=window.save_btn_img,
            anchor="center",
            borderwidth=0,
            command=lambda: self.write_save(
                self.save_name_entry.get().strip()))
        self.submit_button.place(x=self.canvas.winfo_reqwidth() / 2 - 125,
                                 y=200)
        self.canvas.pack()
        self.canvas.update()
