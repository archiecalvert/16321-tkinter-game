'''
File name: leaderboard.py
Author: Archie Calvert
Date: 2024-11-20
Description:
    This file allows for an object (Main Menu) to be created, and will allow
    for the user to navigate the game.
'''

import os
import sys
from tkinter import Label, Button


class Leaderboard:
    '''
    Leaderboard menu which displays the top 10 players games
    in the "data/leaderboard.txt" file. It makes use of a bubble sort when
    loading the data, and is sorted based on the scores in descending order.
    '''
    def load_leaderboard_data(self):
        '''
        Loads leaderboard data from "leaderboard.txt" and adds
        it to an array.
        '''
        def sort_entries(entries):
            '''Bubble sort algorithm to sort the entries into descending order

            Args:
                entries ([[string, int, int]]): an array that contains the
                                                leaderboard entries
                                                (name, level, score)

            Returns:
                [[string, int, int]] : the sorted array of entries
            '''
            length = len(entries)
            for i in range(length):
                # As the smallest item will move to the top after each
                # pass, "i" can be subtracted
                for j in range(length - i - 1):
                    if entries[j+1][2] > entries[j][2]:
                        # Swaps the items around in the array
                        temp = entries[j]
                        entries[j] = entries[j+1]
                        entries[j+1] = temp
            return entries

        loaded_data = []
        leaderboard_file = open("data/leaderboard.txt", "r")
        for line in leaderboard_file:
            loaded_data.append(line.split(","))
        leaderboard_file.close()
        data = []
        # Puts the loaded data into an array
        for i in range(len(loaded_data)):
            data.append([loaded_data[i][0],
                         int(loaded_data[i][1]),
                         int(loaded_data[i][2].replace("\n", ""))])
        sorted_data = sort_entries(data)
        return sorted_data

    def return_to_menu(self):
        '''Removes all leaderboard assets and returns to the main menu.'''
        self.canvas.delete("all")
        self.name_title.destroy()
        self.level_title.destroy()
        self.score_title.destroy()
        self.main_menu_button.destroy()
        from states.main_menu import MainMenu
        for entry in self.entries:
            entry.destroy()
        MainMenu(self.window, self.canvas)

    def __init__(self, window, canvas):
        '''
        The constructor for the leaderboard

        Args:
            window (object): the main tkinter window object
            canvas (object): the main tkinter canvas object where the
                             leaderboard is displayed
        '''
        self.canvas = canvas
        self.window = window
        self.WINDOW_WIDTH = self.canvas.winfo_reqwidth()
        self.WINDOW_HEIGHT = self.canvas.winfo_reqheight()
        self.title = canvas.create_image(self.WINDOW_WIDTH/2, 100,
                                         image=self.window.leaderboard_title,
                                         anchor="center")
        # background rectangle
        self.canvas.create_rectangle(150,
                                     190,
                                     self.canvas.winfo_reqwidth() - 150,
                                     self.canvas.winfo_reqheight() - 150,
                                     fill="#202020")
        # Text for the "Player" table header
        self.name_title = Label(self.canvas,
                                width=15,
                                text="Player",
                                fg="white",
                                bg="#202020",
                                font=("Arial", 20, "bold"))
        self.name_title.place(x=self.WINDOW_WIDTH/2 - 415 - 15, y=200)
        # Text for the "Level" table header
        self.level_title = Label(self.canvas,
                                 width=15,
                                 text="Level",
                                 fg="white",
                                 bg="#202020",
                                 font=("Arial", 20, "bold"))
        self.level_title.place(x=self.WINDOW_WIDTH/2 - 115 - 15, y=200)
        # Text for the "Score" table header
        self.score_title = Label(self.canvas,
                                 width=15,
                                 text="Score",
                                 fg="white",
                                 bg="#202020",
                                 font=("Arial", 20, "bold"))
        self.score_title.place(x=self.WINDOW_WIDTH/2 + 185 - 15, y=200)
        # Gets the sorted leaderboard data
        data = self.load_leaderboard_data()
        self.entries = []
        # limits the leaderboard to the top 10 players
        if(len(data) > 10):
            entries_length = 10
        else:
            entries_length = len(data)
        for i in range(entries_length):
            # name entry
            self.entries.append(Label(self.canvas,
                                      width=15,
                                      text=f"{i+1}. {str(data[i][0])}",
                                      fg="white",
                                      bg="#303030",
                                      font=("Arial", 20, "bold")))
            self.entries[len(self.entries) - 1].place(
                x=self.WINDOW_WIDTH/2 - 430,
                y=250 + (30*i))
            # level entry
            self.entries.append(Label(self.canvas,
                                      width=15,
                                      text=data[i][1],
                                      fg="white",
                                      bg="#303030",
                                      font=("Arial", 20, "bold")))
            self.entries[len(self.entries) - 1].place(
                x=self.WINDOW_WIDTH/2 - 130,
                y=250 + (30*i))
            # score entry
            self.entries.append(Label(self.canvas,
                                      width=15,
                                      text=data[i][2],
                                      fg="white",
                                      bg="#303030",
                                      font=("Arial", 20, "bold")))
            self.entries[len(self.entries) - 1].place(
                x=self.WINDOW_WIDTH/2 + 170,
                y=250 + (30*i))
        self.main_menu_button = Button(self.canvas,
                                       image=self.window.main_menu_btn_img,
                                       command=self.return_to_menu)
        self.main_menu_button.place(
            x=self.canvas.winfo_reqwidth()/2 - 125,
            y=590)
