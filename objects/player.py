import math
import os
from objects.bullet import Bullet

class Player:
    
    PLAYER_WIDTH = 100
    PLAYER_HEIGHT = 30
    MAX_ACCELERATION = 10
    DECELERATION = 0.1
    
    health = 100
    accelerationX = 0
    velocityX = 0
    bullets = []
    def move_player(self):
        self.velocityX += self.accelerationX
        self.canvas.move(self.sprite, self.velocityX, 0)
        player_coords = self.canvas.coords(self.sprite)
        #if the player is touching the left bound of the screen
        if(player_coords[0] < 0):
            self.velocityX = 0
            self.accelerationX = 0
            #moves the player so its left side is touching the left boundary
            self.canvas.move(self.sprite, -player_coords[0], 0)
        #if the player is touching the right bound of the screen
        if(player_coords[2] > self.canvas.winfo_reqwidth()):
            self.velocityX = 0
            self.accelerationX = 0
            #moves the player so its right side is touching the right boundary
            self.canvas.move(self.sprite, self.canvas.winfo_reqwidth() - player_coords[2], 0)
        pass

    def handle_keyboard_input(self, event):
        if(abs(self.accelerationX) < self.MAX_ACCELERATION):
            if(event.char.lower() == "a"):
                self.accelerationX -= 0.5
            if(event.char.lower() == "d"):
                self.accelerationX += 0.5   
        pass
    def handle_mouse_input(self, event):
        #LEFT CLICK
        if(event.num == 1):
            self.bullets.append(Bullet(self.window, self.canvas, 0, 5, 280, 1000))
            pass
        pass
    def __init__(self, window, canvas):
        self.window = window
        self.canvas = canvas
        y = self.canvas.winfo_reqheight() - 50
        self.sprite = canvas.create_rectangle((self.canvas.winfo_reqwidth() - self.PLAYER_WIDTH)/2, (self.canvas.winfo_reqheight() - self.PLAYER_HEIGHT)/2, (self.canvas.winfo_reqwidth() + self.PLAYER_WIDTH)/2,  (self.canvas.winfo_reqheight() + self.PLAYER_HEIGHT)/2, fill='red')
        self.window.bind("<Key>", self.handle_keyboard_input)
        self.window.bind("<Button>", self.handle_mouse_input)
        
        pass
    def update(self):
        self.move_player()
        if(abs(self.velocityX) > 0 and abs(self.accelerationX > 0.5)):
            if self.velocityX < 0:
                self.accelerationX += self.DECELERATION
            else:
                self.accelerationX -= self.DECELERATION
        for bullet in self.bullets:
            bullet.update()
    