from tkinter import Tk, Canvas, PhotoImage
from PIL import Image, ImageTk
from states.main_menu import MainMenu

WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 720
current_level = None
def configure_window():
    ''' Configures the window to be fixed size and non-resizable.'''
    window.resizable(False, False)
    window.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
    window.title("Mothership")

if __name__ == "__main__":
    window = Tk()
    canvas = Canvas(window, width=WINDOW_WIDTH, height=WINDOW_HEIGHT, bg="black")
    canvas.pack()
    configure_window()
    state = MainMenu(window, canvas)
    window.mainloop()