'''
filename: main_menu.py
Archie Calvert - 2024
'''

from tkinter import Tk, Canvas, PhotoImage, Label, Button
from PIL import Image, ImageTk




class MainMenu:
    def start_game(self, *args):
        '''This function handles the state swap between the main menu and the main game.'''
        from states.main_game import MainGame
        self.remove_assets()
        MainGame(self.window, self.canvas, 1, 0)
    def open_leaderboard(self, *args):
        '''This function opens the leaderboard state and clears the screen'''
        from states.leaderboard import Leaderboard
        self.remove_assets()
        Leaderboard(self.window, self.canvas)
        pass
    def open_bindings(self, *args):
        '''This function opens the binding menu and clears the screen'''
        self.remove_assets()
        pass
    def open_how_to(self, *args):
        '''This function opens the "how to" menu and clears the screen'''
        self.remove_assets()
        pass
    def remove_assets(self):
        self.start_button.destroy()
        self.how_to_button.destroy()
        self.bindings_button.destroy()
        self.leaderboard_button.destroy()
        self.canvas.delete("all") #clears the canvas of all objects
       
    def __init__(self, window, canvas):
        #Button Font - Unispace 36px
        #Creates the logo image of size 487x300, and places it in image1 on the canvas
        #Makes use of the PIL to resize the image
        self.canvas = canvas
        self.window = window
        logo_img = ImageTk.PhotoImage(Image.open("assets/logo.png"))
        canvas.create_image(canvas.winfo_reqwidth()/2, 200, image=logo_img, anchor="center")
        canvas.image1 = logo_img
        
        #Makes use of the PIL to resize the image, and binds left click of the mouse to call "start_game()"
        self.start_button = Button(self.canvas, image=self.window.start_btn, anchor="center", command=self.start_game, borderwidth=0)
        self.start_button.place(x=self.canvas.winfo_reqwidth()/2 - 125, y=400)
        
        #Leaderboard button variables
        self.leaderboard_button = Button(self.canvas, image=self.window.leaderboard_btn_img, borderwidth=0, command=self.open_leaderboard)
        self.leaderboard_button.place(x=self.canvas.winfo_reqwidth()/2 + 150 + 75 + 12, y=550)
        
        #bindings menu button variables
        self.bindings_button = Button(self.canvas, image=self.window.bindings_btn, borderwidth=0, command = self.open_bindings)
        self.bindings_button.place(x=self.canvas.winfo_reqwidth()/2 - 400 + 75 -12, y=550)
        
        #how to menu button variables
        self.how_to_button = Button(self.canvas, image=self.window.how_to_btn, borderwidth=0, command = self.open_how_to)
        self.how_to_button.place(x=self.canvas.winfo_reqwidth()/2 - 62, y=550)
        pass