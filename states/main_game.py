from objects.player import Player
from objects.bullet import Bullet
import random
import os
class MainGame:
    FPS = 100
    STAR_COUNT = 50
    STAR_SPEED = 2
    enemies = []
    stars = []
    star_coordinates = []
    bullets = []
    pause = False
    player_velocity = [0,0]
    max_player_velocity = 10
    acceleration = [0,0]
    player_coordinates = [0,0]

    def normalise(self, x, y):
        magnitude = (x**2 + y**2)**0.5
        if(magnitude == 0): return [0,0]
        return [x/magnitude, y/magnitude]
    
    def shoot_bullet(self, x, y):
        self.bullets.append(Bullet(self.window, self.canvas, x, y))
        
        pass
    def handle_keyboard_input(self, event):
        if(event.char.lower() == "w"):
            self.acceleration[1] = -0.5
        if(event.char.lower() == "a"):
            self.acceleration[0] = -0.5
        if(event.char.lower() == "s"):
            self.acceleration[1] = 0.5
        if(event.char.lower() == "d"):
            self.acceleration[0] = 0.5
        if(event.char.lower() == "p"):
            self.pause = not self.pause
        pass
    def handle_mouse_input(self, event):
        if(event.num == 1):
            self.shoot_bullet(event.x, event.y)
    def move_world(self):
        '''Updates the position of the player object in the game world. This offsets the world objects'''
        
        self.player_velocity[0] += self.acceleration[0]
        self.player_velocity[1] += self.acceleration[1]
        
        #Normalises the vector so that the velocity is correct on diagonals
        self.player_velocity = self.normalise(self.player_velocity[0], self.player_velocity[1])
        self.player_velocity[0] *= self.max_player_velocity
        self.player_velocity[1] *= self.max_player_velocity
        
        #updates the player position
        self.player_coordinates[0] += self.player_velocity[0]
        self.player_coordinates[1] += self.player_velocity[1]
        
    def __init__(self, window, canvas):
        self.WINDOW_WIDTH = canvas.winfo_reqwidth()
        self.WINDOW_HEIGHT = canvas.winfo_reqheight()
        self.window = window
        self.canvas = canvas
        #Creates stars and distributes them randomly on screen
        for i in range(self.STAR_COUNT):
            x = random.randint(0, self.WINDOW_WIDTH)
            y = random.randint(0, self.WINDOW_HEIGHT)
            self.stars.append(self.canvas.create_rectangle(x, y, x+5, y+5, fill="white"))
            self.star_coordinates.append([x, y])
        self.player = Player(self.window, self.canvas)
        self.window.bind("<Key>", self.handle_keyboard_input)
        self.window.bind("<Button>", self.handle_mouse_input)
        self.game_loop()
        

    def update_stars(self):
        count = 0
        for star in self.stars:
            #places the star at its initial position, and then offsets by the player position
            self.canvas.coords(star, self.star_coordinates[count][0] - self.player_coordinates[0], -self.player_coordinates[1] + self.star_coordinates[count][1], -self.player_coordinates[0] + 5 + self.star_coordinates[count][0], -self.player_coordinates[1] + 5 + self.star_coordinates[count][1])
            count +=1
                 
                
                
    def update_bullets(self):
        for bullet in self.bullets:
            bullet.update()
        
    def game_loop(self):
        '''Responsible for updating all game objects in the game. It runs at a fixed framerate stated by the constant "FPS"'''
        
        if(not self.pause):
            self.player.update()
            self.move_world()
            self.update_stars()
            for bullet in self.bullets:
                bullet.update()
        #Updates the game loop after 1/FPS seconds
        self.window.after(int(1000/self.FPS), self.game_loop)