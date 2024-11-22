'''
File name: main_game.py
Author: Archie Calvert
Date: 2024-11-20
Description:
    Allows for the user to enter their save name
'''

from tkinter import Entry, Button


class LoadSaveMenu:
    '''
    Searches the data directory for the save file
    '''

    def try_load_save(self, name):
        '''This function loads a save game from the specified name'''
        if (name == "bindings"):
            return
        try:
            print(f"data/{name}.txt")
            save_file = open(f"saves/{name}.txt")
            data = []
            for line in save_file:
                data.append(line)
            save_file.close()
            data = data[0].split(",")
            self.destroy()
            from states.main_game import MainGame
            MainGame(self.window,
                     self.canvas,
                     int(data[0]),
                     int(data[1]),
                     int(data[2]))
        except Exception:
            print("Error - Save couldn't be found")

    def load_main_menu(self):
        '''
        Function that clears the screen and loads the main menu
        '''
        self.destroy()
        from states.main_menu import MainMenu
        MainMenu(self.window, self.canvas)

    def destroy(self):
        '''
        Function that removes all the assets from the screen
        '''
        self.save_name_entry.destroy()
        self.submit_button.destroy()
        self.main_menu_button.destroy()

    def __init__(self, window, canvas):
        '''
        Constructor for the LoadSaveMenu object

        Args:
            window (object): the main tkinter window object
            canvas (object): the main tkinter canvas object
        '''
        self.window = window
        self.canvas = canvas
        self.save_name_entry = Entry(canvas,
                                     bg="#202020",
                                     fg="white",
                                     font=("Arial", 15, "bold"),
                                     borderwidth=0,
                                     width=25)
        self.save_name_entry.place(x=self.canvas.winfo_reqwidth() / 2 - 125,
                                   y=242)
        self.submit_button = Button(
            self.canvas,
            image=self.window.load_save_btn_img_large,
            anchor="center",
            borderwidth=0,
            command=lambda: self.try_load_save(
                self.save_name_entry.get().strip()))
        self.submit_button.place(x=self.canvas.winfo_reqwidth() / 2 - 250,
                                 y=400)
        self.main_menu_button = Button(self.canvas,
                                       image=self.window.main_menu_btn_img,
                                       anchor="center",
                                       borderwidth=0,
                                       command=self.load_main_menu)
        self.main_menu_button.place(x=self.canvas.winfo_reqwidth() / 2 + 50,
                                    y=400)
