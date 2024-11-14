import math
import os
from objects.bullet import Bullet

class Player:
    
    PLAYER_WIDTH = 20
    PLAYER_HEIGHT = 20    
    health = 100
    def __init__(self, window, canvas):
        self.window = window
        self.canvas = canvas
        y = self.canvas.winfo_reqheight() - 50
        #creates a player rectangle at the center of the screen
        self.sprite = canvas.create_rectangle((self.canvas.winfo_reqwidth() - self.PLAYER_WIDTH)/2, (self.canvas.winfo_reqheight() - self.PLAYER_HEIGHT)/2, (self.canvas.winfo_reqwidth() + self.PLAYER_WIDTH)/2,  (self.canvas.winfo_reqheight() + self.PLAYER_HEIGHT)/2, fill='red')
        
        pass
    def update(self):
        return

    