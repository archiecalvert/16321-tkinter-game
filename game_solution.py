from tkinter import Tk, Canvas
def configure_window():
    window.resizable(False, False)
    window.geometry("1280x720")
    window.title("[PLACEHOLDER]")
    canvas = Canvas(window, width=1280, height=720, bg="black")
    canvas.pack()

global window
global canvas
window = Tk()
canvas = None
configure_window()
window.mainloop()