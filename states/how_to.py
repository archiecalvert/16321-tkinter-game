'''
File name: how_to.py
Author: Archie Calvert
Date: 2024-11-20
Description:
    This file holds an object that creates the window for the "How to" menu.
    It shows the user how to play the game, and offers a hint on how to
    activate cheat codes.
'''

from tkinter import Label, Button


class HowToMenu:
    """
    Main class for the "How To" menu. It will unload itself when the main
    menu button is pressed.
    """
    mothership_content = ("""The main target is the mothership.
It fires the fastest and has the most health!
To progress to the next level, you need to defeat the ship!""")
    enemy_content = ("""These are the secondary targets.
They increase in numbers the more you progress, and
will follow you around space to shoot you down!""")
    hint_content = "HINT: if you feel outnumbered, refer back to this hint."

    def return_to_menu(self):
        '''
        Will return to the Main Menu by destroying all of the assets on screen
        and creating a new instance of MainMenu
        '''
        self.mothership_text.destroy()
        self.enemy_text.destroy()
        self.main_menu_button.destroy()
        self.hint_text.destroy()
        self.canvas.delete("all")
        from states.main_menu import MainMenu
        MainMenu(self.window, self.canvas)

    def __init__(self, window, canvas):
        '''
        The constructor for the How To menu

        Args:
            window (object): the main tkinter window object
            canvas (object): the main tkinter canvas object
        '''
        self.canvas = canvas
        self.window = window
        self.title = self.canvas.create_image(self.canvas.winfo_reqwidth()/2,
                                              150,
                                              image=self.window.how_to_title,
                                              anchor="center")
        # MOTHERSHIP DETAILS
        self.mothership_text = Label(text=self.mothership_content,
                                     fg="white",
                                     bg="#202020",
                                     font=("Arial", 20, "bold"),
                                     pady=20,
                                     padx=20,
                                     width=45)
        self.canvas.create_image(200,
                                 260,
                                 image=self.window.mothership_how_to)
        self.mothership_text.place(x=335,
                                   y=200)
        # ENEMY DETAILS
        self.enemy_text = Label(text=self.enemy_content,
                                fg="white",
                                bg="#202020",
                                font=("Arial", 20, "bold"),
                                pady=20,
                                padx=20,
                                width=45)
        self.canvas.create_image(200,
                                 420,
                                 image=self.window.enemy_how_to)
        self.enemy_text.place(x=335,
                              y=350)
        # Main Menu button variables
        self.main_menu_button = Button(self.canvas,
                                       image=self.window.main_menu_btn_img,
                                       anchor="center", borderwidth=0,
                                       command=self.return_to_menu)
        self.main_menu_button.place(x=self.canvas.winfo_reqwidth()/2 - 125,
                                    y=550)
        self.hint_text = Label(text=self.hint_content,
                               fg="white",
                               bg="black",
                               font=("Arial", 13, "bold"),
                               width=45)
        self.hint_text.place(x=self.canvas.winfo_reqwidth()/2 - 220,
                             y=510)
