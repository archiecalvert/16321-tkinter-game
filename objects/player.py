import math
import os
from objects.bullet import Bullet

class Player:
    MAX_PLAYER_VELOCITY = 10
    PLAYER_WIDTH = 20
    PLAYER_HEIGHT = 20    
    health = 100
    is_invincible = False
    #Movement variables
    velocity = [0,0]
    acceleration = [0,0]
    coordinates = [0,0]
    def get_position(self):
        return self.coordinates
    def normalise(self, x, y):
        '''Returns the normalised version of the vector (x,y) so that it becomes a unit vector'''
        magnitude = (x**2 + y**2)**0.5
        if(magnitude == 0): return [0,0]
        return [x/magnitude, y/magnitude]
    def move_player(self, event):
        #using acceleration makes the movement more smoother/fluid
        #movement keys
        if(event.char.lower() == "w"):
            self.acceleration[1] = -0.5
        if(event.char.lower() == "a"):
            self.acceleration[0] = -0.5
        if(event.char.lower() == "s"):
            self.acceleration[1] = 0.5
        if(event.char.lower() == "d"):
            self.acceleration[0] = 0.5
    def update(self):
        self.velocity[0] += self.acceleration[0]
        self.velocity[1] += self.acceleration[1]
        
        #Normalises the vector so that the velocity is correct on diagonals/constant magnitude
        self.velocity = self.normalise(self.velocity[0], self.velocity[1])
        self.velocity[0] *= self.MAX_PLAYER_VELOCITY
        self.velocity[1] *= self.MAX_PLAYER_VELOCITY
        
        #updates the players world position
        self.coordinates[0] += self.velocity[0]
        self.coordinates[1] += self.velocity[1]
        return 
    def __init__(self, window, canvas, lives):
        self.window = window
        self.canvas = canvas
        self.lives = lives
        
        y = self.canvas.winfo_reqheight() - 50
        #creates a player rectangle at the center of the screen
        self.sprite = canvas.create_rectangle((self.canvas.winfo_reqwidth() - self.PLAYER_WIDTH)/2, (self.canvas.winfo_reqheight() - self.PLAYER_HEIGHT)/2, (self.canvas.winfo_reqwidth() + self.PLAYER_WIDTH)/2,  (self.canvas.winfo_reqheight() + self.PLAYER_HEIGHT)/2, fill='red')
    

    