'''
File name: bindings.py
Author: Archie Calvert
Date: 2024-11-20
Description:
    This state allows for the player to enter their custom key binds
    for the game.
    When the player submits their values, it will check to see if the
    entered value lies in the valid lists.
'''

from tkinter import Label, Button, Entry, OptionMenu


class BindingsMenu:
    """
    This class will create it's assets on the main window, and
    will validate the users inputs based on the lists "VALID_KEYS"
    and "VALID_MOUSE_BUTTONS".
    """
    VALID_KEYS = ['a', 'b', 'c', 'd', 'e', 'f', 'g',
                  'h', 'i', 'j', 'k', 'l', 'm', 'n',
                  'o', 'p', 'q', 'r', 's', 't', 'u',
                  'v', 'w', 'x', 'y', 'z', 'up', 'down', 'left', 'right']
    VALID_MOUSE_BUTTONS = ["left", "right"]

    def return_to_menu(self):
        '''
        Removes all of the assets from the screen and creates a
        new MainMenu instance
        '''
        self.canvas.delete("all")
        self.main_menu_button.destroy()
        self.up_entry.destroy()
        self.down_entry.destroy()
        self.right_entry.destroy()
        self.left_entry.destroy()
        self.control_text.destroy()
        self.shoot_entry.destroy()
        self.save_button.destroy()
        from states.main_menu import MainMenu
        MainMenu(self.window, self.canvas)

    def write_bindings(self):
        '''
        Writes the key bindings from the Entry boxes and validates
        them. If valid, it writes them to "bindings.txt"
        '''
        # checks to see if the inputs are all valid
        if(self.up_entry.get().strip().lower() in self.VALID_KEYS and
           self.down_entry.get().strip().lower() in self.VALID_KEYS and
           self.left_entry.get().strip().lower() in self.VALID_KEYS and
           self.right_entry.get().strip().lower() in self.VALID_KEYS and
           self.shoot_entry.get().strip().lower() in self.VALID_MOUSE_BUTTONS):
            binding_file = open("data/bindings.txt", "w")
            # Formats and writes the data for the bindings to the binding file
            binding_file.write(f"{self.up_entry.get().strip().lower()}\n")
            binding_file.write(f"{self.down_entry.get().strip().lower()}\n")
            binding_file.write(f"{self.left_entry.get().strip().lower()}\n")
            binding_file.write(f"{self.right_entry.get().strip().lower()}\n")
            binding_file.write(f"{self.shoot_entry.get().strip().lower()}\n")
            binding_file.close()
            print("Written to file")
            return
        print("Error occured when writing bindings")

    def get_bindings(self):
        '''
        Reads the bindings from "bindings.txt" and returns them as a list.

        Returns:
            [string, string. string, string, string]: the characters/keys
                                                      for the bindings
        '''
        bindings_file = open("data/bindings.txt", "r")
        data = []
        for line in bindings_file:
            data.append(line)
        bindings_file.close()
        # places the binds from the "bindings.txt" file into the entry boxes
        self.up_entry.insert(0, data[0].strip())
        self.down_entry.insert(0, data[1].strip())
        self.left_entry.insert(0, data[2].strip())
        self.right_entry.insert(0, data[3].strip())
        self.shoot_entry.insert(0, data[4].strip())
        return data

    def __init__(self, window, canvas):
        '''
        Constructor for the BindingsMenu object

        Args:
            window (object): the main tkinter window object
            canvas (object): the main tkinter canvas object
        '''
        self.canvas = canvas
        self.window = window
        self.title = self.canvas.create_image(self.canvas.winfo_reqwidth()/2,
                                              150,
                                              image=self.window.bindings_title,
                                              anchor="center")
        self.control_text = Label(text="Up\n\nDown\n\nLeft\n\nRight\n\nShoot",
                                  fg="white",
                                  bg="#202020",
                                  font=("Arial", 15, "bold"),
                                  pady=20,
                                  padx=20,
                                  width=7)
        self.control_text.place(x=self.canvas.winfo_reqwidth()/2 - 150,
                                y=220)
        self.up_entry = Entry(canvas,
                              bg="#202020",
                              fg="white",
                              font=("Arial", 15, "bold"),
                              borderwidth=0,
                              width=5)
        self.up_entry.place(x=self.canvas.winfo_reqwidth()/2 + 25,
                            y=242)
        self.down_entry = Entry(canvas,
                                bg="#202020",
                                fg="white",
                                font=("Arial", 15, "bold"),
                                borderwidth=0,
                                width=5)
        self.down_entry.place(x=self.canvas.winfo_reqwidth()/2 + 25,
                              y=288)
        self.left_entry = Entry(canvas,
                                bg="#202020",
                                fg="white",
                                font=("Arial", 15, "bold"),
                                borderwidth=0,
                                width=5)
        self.left_entry.place(x=self.canvas.winfo_reqwidth()/2 + 25,
                              y=336)
        self.right_entry = Entry(canvas,
                                 bg="#202020",
                                 fg="white",
                                 font=("Arial", 15, "bold"),
                                 borderwidth=0,
                                 width=5)
        self.right_entry.place(x=self.canvas.winfo_reqwidth()/2 + 25,
                               y=383)
        self.shoot_entry = Entry(canvas,
                                 bg="#202020",
                                 fg="white",
                                 font=("Arial", 15, "bold"),
                                 borderwidth=0,
                                 width=5)
        self.shoot_entry.place(x=self.canvas.winfo_reqwidth()/2 + 25,
                               y=436)

        self.main_menu_button = Button(self.canvas,
                                       image=self.window.main_menu_btn_img,
                                       anchor="center",
                                       borderwidth=0,
                                       command=self.return_to_menu)
        self.main_menu_button.place(x=self.canvas.winfo_reqwidth()/2 + 25,
                                    y=550)
        self.save_button = Button(self.canvas,
                                  image=self.window.save_btn_img,
                                  anchor="center",
                                  borderwidth=0,
                                  command=self.write_bindings)
        self.save_button.place(x=self.canvas.winfo_reqwidth()/2 - 275,
                               y=550)
        self.bindings = self.get_bindings()
