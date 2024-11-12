from tkinter import Tk, Canvas, PhotoImage
from PIL import Image, ImageTk

WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 720
#########################################################################################
class MainGame:
    FPS = 100
    is_running = False
    enemies = []
    def __init__(self, window):
        self.is_running = True
        self.player = Player()
        self.window = window
        self.game_loop()
    
    def game_loop(self):
        '''Responsible for updating all game objects in the game. It runs at a fixed framerate stated by the constant "FPS"'''
        print(str(1000/self.FPS))
        self.window.after(int(1000/self.FPS), self.game_loop)
    
class MainMenu:
    def start_game(*args):
        '''This function handles the state swap between the main menu and the main game.'''
        canvas.delete("all") #clears the canvas of all objects
        game_state = MainGame(window)

    def __init__(self):
        #Creates the logo image of size 487x300, and places it in image1 on the canvas
        #Makes use of the PIL to resize the image
        logo_img = ImageTk.PhotoImage(Image.open("assets/logo.png").resize((487, 300)))
        canvas.create_image(WINDOW_WIDTH/2, 200, image=logo_img, anchor="center")
        canvas.image1 = logo_img
        
        #Creates the logo image of size 250x91, and places it in image2 on the canvas
        #Makes use of the PIL to resize the image, and binds left click of the mouse to call "start_game()"
        start_img = ImageTk.PhotoImage(Image.open("assets/start.png").resize((250, 91)))
        start_btn = canvas.create_image(WINDOW_WIDTH/2, 500, image=start_img, anchor="center")
        canvas.image2 = start_img
        canvas.tag_bind(start_btn, "<Button-1>", self.start_game)
        pass
    
#########################################################################################
class Player:
        player_health = 100
        def __init__(self):
            self.sprite = canvas.create_rectangle(0,0, 50,50)
            pass
        def move_player(self, event, directi):
            pass     
#########################################################################################
class Enemy:
    def __init__(self, health, x, speed):
        self.x = x
        self. health = health
        self.speed = speed
        self.sprite = canvas.draw_rectangle(0,0,0,0)
    
    def move_self(self):
        pass
        
        

#########################################################################################

def configure_window():
    ''' Configures the window to be fixed size and non-resizable.'''
    window.resizable(False, False)
    window.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
    window.title("[PLACEHOLDER]")

window = Tk()
#Creates a canvas to draw the game assets to
canvas = Canvas(window, width=WINDOW_WIDTH, height=WINDOW_HEIGHT, bg="black")
canvas.pack()
configure_window()

game_state = MainMenu()

window.mainloop()