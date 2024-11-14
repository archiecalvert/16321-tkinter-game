'''
filename: main_menu.py
Archie Calvert - 2024
'''

from tkinter import Tk, Canvas, PhotoImage
from PIL import Image, ImageTk

from states.main_game import MainGame

class MainMenu:
    def start_game(self, *args):
        '''This function handles the state swap between the main menu and the main game.'''
        self.canvas.delete("all") #clears the canvas of all objects
        MainGame(self.window, self.canvas)
        
    def __init__(self, window, canvas):
        #Creates the logo image of size 487x300, and places it in image1 on the canvas
        #Makes use of the PIL to resize the image
        self.canvas = canvas
        self.window = window
        logo_img = ImageTk.PhotoImage(Image.open("assets/logo.png").resize((487, 300)))
        canvas.create_image(canvas.winfo_reqwidth()/2, 200, image=logo_img, anchor="center")
        #canvas.image1 = logo_img

        #Creates the logo image of size 250x91, and places it in image2 on the canvas
        #Makes use of the PIL to resize the image, and binds left click of the mouse to call "start_game()"
        start_img = ImageTk.PhotoImage(Image.open("assets/start.png").resize((250, 91)))
        start_btn = canvas.create_image(canvas.winfo_reqwidth()/2, 500, image=start_img, anchor="center")
        canvas.image2 = start_img
        canvas.tag_bind(start_btn, "<Button-1>", self.start_game)
        pass