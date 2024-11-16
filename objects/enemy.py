import random
from tkinter import Tk, Canvas, PhotoImage
from PIL import Image, ImageTk
from objects.bullet import Bullet
class Enemy:
    MAX_VELOCITY = 7
    WIDTH = 50
    HEIGHT = 50
    acceleration = [0,0]
    velocity = [0,0]
    bullet_delay = 10
    def normalise(self, x, y):
        magnitude = (x**2 + y**2)**0.5
        #Avoids division by zero error
        if(magnitude == 0): return [0,0]
        return [x/magnitude, y/magnitude]
    def shoot_turret(self, player, ship_ref, speed, size):
        ship_ref = self.sprite

        ship_pos = [self.canvas.coords(self.sprite)[0] + self.player.coordinates[0],
                    self.canvas.coords(self.sprite)[1] + self.player.coordinates[1]]
        
        window_width = self.canvas.winfo_reqwidth()
        window_height = self.canvas.winfo_reqheight()
        entity = Bullet(self.window,
                        self.canvas,
                        ship_pos,
                        [player.coordinates[0] + window_width/2,
                         player.coordinates[1] + window_height/2],
                        speed,
                        size,
                        damage=5,
                        colour="green")
        
        entity.ignore_enemies = True
        return entity
    def move_self(self):
        #using acceleration makes the movement more floaty
        player_screen_coordinates = self.canvas.coords(self.player.sprite)
        self_screen_coordinates = self.canvas.coords(self.sprite)
        if(self_screen_coordinates[0] < player_screen_coordinates[0]):
            self.acceleration[0] = self.acceleration_change
        if(self_screen_coordinates[1] < player_screen_coordinates[1]):
            self.acceleration[1] = self.acceleration_change
        if(self_screen_coordinates[0] > player_screen_coordinates[0]):
            self.acceleration[0] = -self.acceleration_change
        if(self_screen_coordinates[1] > player_screen_coordinates[1]):
            self.acceleration[1] = -self.acceleration_change
    
        self.velocity[0] += self.acceleration[0]
        self.velocity[1] += self.acceleration[1]
        
        #Normalises the vector so that the velocity is correct on diagonals/constant magnitude
        self.velocity = self.normalise(self.velocity[0], self.velocity[1])
        self.velocity[0] *= self.MAX_VELOCITY
        self.velocity[1] *= self.MAX_VELOCITY
        
        #updates the players world position
        self.coordinates[0] += self.velocity[0]
        self.coordinates[1] += self.velocity[1]
        #Moves the enemy towards the player, and offset by the players coordinates
        self.canvas.coords(self.sprite, self.coordinates[0] - self.player.coordinates[0],
                           self.coordinates[1] - self.player.coordinates[1],
                           self.WIDTH + self.coordinates[0] - self.player.coordinates[0],
                           self.HEIGHT + self.coordinates[1] - self.player.coordinates[1])
    def update(self, *args):
        self.bullet_delay -= 1
        if(self.bullet_delay < 0):
            self.bullet_delay = self.bullet_delay_store
        self.move_self()
    def __init__(self, window, canvas, health, speed, origin, player,):#
        self.acceleration_change = random.randint(1,5)/10
        self.bullet_delay = self.bullet_delay_store = random.randint(50, 100)
        self.canvas = canvas
        self.window = window
        self.health = health
        self.speed = speed
        self.player = player
        self.coordinates = origin
        '''ufo_img = ImageTk.PhotoImage(Image.open("assets/enemy.png").resize((self.WIDTH, self.HEIGHT)))
        self.sprite = Label
        start_btn = canvas.create_image(canvas.winfo_reqwidth()/2, 500, image=start_img, anchor="center")'''
        self.sprite = canvas.create_rectangle(origin[0], origin[1], origin[0] + self.WIDTH, origin[1] + self.HEIGHT, fill="purple")
