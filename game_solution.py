'''
File name: game_solution.py
Author: Archie Calvert
Date: 2024-11-20
Description: 
    This is the main file that should be run when wanting to play the game.
    It will create and configure the main tkinter window, and load in the main menu.
'''

from tkinter import Tk, Canvas
from PIL import Image, ImageTk
from states.main_menu import MainMenu

WINDOW_WIDTH = 1480
WINDOW_HEIGHT = 920


def configure_window():
    '''Function that configures the main Tkinter window.

    Configures the window to be fixed size and non-resizable, and loads in the assets which
    can be accessed by the rest of the program.
    '''
    window.resizable(False, False)
    window.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
    window.title("Mothership")
    # MAIN GAME ASSETS
    window.ufo = ImageTk.PhotoImage(Image.open("assets/enemy.png").resize((60, 60)))
    window.player_img = ImageTk.PhotoImage(Image.open("assets/player.png").resize((60, 60)))
    # ASSET BELOW GENERATED AT https://www.textstudio.com/
    window.level_complete_image = ImageTk.PhotoImage(Image.open("assets/level_complete.png").resize((512, 108)))
    window.mothership_image = ImageTk.PhotoImage(Image.open("assets/mothership.png").resize((32*10, 16*10)))
    # ASSET BELOW GENERATED AT https://www.textstudio.com/
    window.game_over_image = ImageTk.PhotoImage(Image.open("assets/game_over.png").resize((512, 200)))

    # TITLES
    # ASSET BELOW GENERATED AT https://www.textstudio.com/
    window.leaderboard_title = ImageTk.PhotoImage(Image.open("assets/leaderboard.png"))
    # ASSET BELOW GENERATED AT https://www.textstudio.com/
    window.paused_title = ImageTk.PhotoImage(Image.open("assets/paused.png").resize((512, 176)))
    # ASSET BELOW GENERATED AT https://www.textstudio.com/
    window.how_to_title = ImageTk.PhotoImage(Image.open("assets/howtotitle.png").resize((512, 125)))
    # ASSET BELOW GENERATED AT https://www.textstudio.com/
    window.bindings_title = ImageTk.PhotoImage(Image.open("assets/bindingstitle.png").resize((512, 148)))

    # DIFFICULTY MENU
    window.easy_btn_img = ImageTk.PhotoImage(Image.open("assets/easybtn.png").resize((125, 45)))
    window.medium_btn_img = ImageTk.PhotoImage(Image.open("assets/mediumbtn.png").resize((125, 45)))
    window.hard_btn_img = ImageTk.PhotoImage(Image.open("assets/hardbtn.png").resize((125, 45)))

    # MAIN MENU
    window.start_btn = ImageTk.PhotoImage(Image.open("assets/start.png").resize((250, 91)))
    window.leaderboard_btn_img = ImageTk.PhotoImage(Image.open("assets/leaderboardbtn.png").resize((125, 45)))
    window.how_to_btn = ImageTk.PhotoImage(Image.open("assets/howtobtn.png").resize((125, 45)))
    window.bindings_btn = ImageTk.PhotoImage(Image.open("assets/bindingsbtn.png").resize((125, 45)))
    window.load_save_btn_img = ImageTk.PhotoImage(Image.open("assets/loadbtn.png").resize((125, 45)))

    # PAUSE MENU
    window.save_btn_img = ImageTk.PhotoImage(Image.open("assets/savebtn.png").resize((250, 91)))
    window.main_menu_btn_img = ImageTk.PhotoImage(Image.open("assets/mainmenubtn.png").resize((250, 91)))

    # BOSS KEY ASSET
    window.boss_key_img = ImageTk.PhotoImage(Image.open("assets/boss_image.png").resize((WINDOW_WIDTH, WINDOW_HEIGHT)))

    # GAME OVER
    window.continue_btn_img = ImageTk.PhotoImage(Image.open("assets/continuebtn.png").resize((250, 91)))

    # HOW TO ASSETS
    window.mothership_how_to = ImageTk.PhotoImage(Image.open("assets/mothership.png").resize((32*6, 16*6)))
    window.enemy_how_to = ImageTk.PhotoImage(Image.open("assets/enemy.png").resize((16*6, 16*6)))


window = Tk()
canvas = Canvas(window, width=WINDOW_WIDTH, height=WINDOW_HEIGHT, bg="black")
canvas.pack()
configure_window()
MainMenu(window, canvas)
window.mainloop()
