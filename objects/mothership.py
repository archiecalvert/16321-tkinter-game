import random
from objects.bullet import Bullet
class Mothership():
    WIDTH = 300
    HEIGHT = 100
    health = 100
    bullet_delay = 10
    def shoot_turret(self, player, ship_ref, speed, size):
        turret_no = random.randint(1,2)
        ship_pos = [0,0]
        window_width = self.canvas.winfo_reqwidth()
        window_height = self.canvas.winfo_reqheight()
        if(turret_no == 1):
            ship_pos[0] = self.canvas.coords(ship_ref)[0] + 30 + player.coordinates[0]
            ship_pos[1] = self.canvas.coords(ship_ref)[1] + player.coordinates[1] + 50
        else:
            ship_pos[0] = self.canvas.coords(ship_ref)[0] + 290 + player.coordinates[0]
            ship_pos[1] = self.canvas.coords(ship_ref)[1] + player.coordinates[1] + 50
        entity = Bullet(self.window,
                        self.canvas,
                        ship_pos,
                        [player.coordinates[0] + window_width/2,
                         player.coordinates[1] + window_height/2],
                        speed,
                        size,
                        damage=10,
                        colour="green")
        
        entity.ignore_enemies = True
        return entity
    def update(self, player_coordinates):
        self.bullet_delay -= 1
        if(self.bullet_delay < 0):
            self.bullet_delay = self.bullet_delay_store
        '''Moves the ship relative to the player coordinates'''
        self.canvas.coords(self.sprite, self.coordinates[0] - player_coordinates[0],
                           -player_coordinates[1] + self.coordinates[1])
    def __init__(self, window, canvas, health, bullet_delay):
        self.window = window
        self.canvas = canvas
        self.bullet_delay = self.bullet_delay_store = bullet_delay
        #Places the ship in the middle of the screen horizontally, and at the top of the screen
        self.coordinates = [(self.window.winfo_reqwidth() - self.WIDTH)/2, 0]
        self.health = health
        self.sprite = self.canvas.create_image((self.canvas.winfo_reqwidth() - self.WIDTH)/2, 400 - self.HEIGHT/2,
                                               image=self.window.mothership_image, anchor = "nw")
        #self.sprite = self.canvas.create_rectangle((self.canvas.winfo_reqwidth() - self.WIDTH)/2, 400 - self.HEIGHT/2, (self.canvas.winfo_reqwidth() + self.WIDTH)/2, 400 + self.HEIGHT/2, fill="purple")        