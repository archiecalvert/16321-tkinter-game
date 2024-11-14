from objects.player import Player
from objects.bullet import Bullet
from objects.mothership import Mothership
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
    def check_intersecting(self, rectangle_1_coords, rectangle_1_dimensions, rectangle_2_coords, rectangle_2_dimensions):
        #AABB Collision system to detect if the rectangles overlap
        if (rectangle_1_coords[0] < rectangle_2_coords[0] + rectangle_2_dimensions[0] and
            rectangle_1_coords[0] + rectangle_1_dimensions[0] > rectangle_2_coords[0] and
            rectangle_1_coords[1] < rectangle_2_coords[1] + rectangle_2_dimensions[1] and
            rectangle_1_coords[1] + rectangle_1_dimensions[1] > rectangle_2_coords[1]):
            return True
        return False
    def normalise(self, x, y):
        magnitude = (x**2 + y**2)**0.5
        if(magnitude == 0): return [0,0]
        return [x/magnitude, y/magnitude]
    def check_collisions(self):
        for bullet in self.bullets:
            bullet_dimensions = [bullet.get_width(), bullet.get_height()]
            bullet_coords = self.canvas.coords(bullet.get_sprite_reference())
            for enemy in self.enemies:
                enemy_dimensions = [enemy.get_width(), enemy.get_height()]
                enemy_coords = self.canvas.coords(enemy.get_sprite_reference())
                #AABB Collision system to detect if the rectangles overlap
                if(self.check_intersecting(enemy_coords, enemy_dimensions, bullet_coords, bullet_dimensions)):
                    self.canvas.delete(bullet.get_sprite_reference())
                    self.bullets.remove(bullet)
                    enemy.damage(10)
                    #if the enemys health is negative, it is deleted
                    if(enemy.get_health() < 0):
                        self.enemies.remove(enemy)
                        self.canvas.delete(enemy.get_sprite_reference())
    def shoot_bullet(self, x, y):
        self.bullets.append(Bullet(self.window, self.canvas, [self.WINDOW_WIDTH/2, self.WINDOW_HEIGHT/2], [x,y]))
        pass
    def handle_keyboard_input(self, event):
        #using acceleration makes the movement more smoother/fluid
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
        #Detects if the left mouse button is pressed
        if(event.num == 1):
            self.shoot_bullet(event.x, event.y)
    def move_world(self):
        '''Updates the position of the player object in the game world. This offsets the world objects'''
        
        self.player_velocity[0] += self.acceleration[0]
        self.player_velocity[1] += self.acceleration[1]
        
        #Normalises the vector so that the velocity is correct on diagonals/constant magnitude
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
            #creates a white rectangle as a star, and then places it at a random position (x,y)
            self.stars.append(self.canvas.create_rectangle(x, y, x+5, y+5, fill="white"))
            #keeps track of the initial position to allow for them to be offset
            self.star_coordinates.append([x, y])
        self.player = Player(self.window, self.canvas)
        #creates the initial mothership
        self.enemies.append(Mothership(self.window, self.canvas))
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
            bullet.update(self.player_coordinates)
    def update_enemies(self):
        for enemy in self.enemies:
            enemy.update(self.player_coordinates)
            
    def game_loop(self):
        '''Responsible for updating all game objects in the game. It runs at a fixed framerate stated by the constant "FPS"'''
        
        if(not self.pause):
            self.player.update()
            self.move_world()
            self.update_stars()
            self.update_enemies()
            self.update_bullets()
            self.check_collisions()
        #Updates the game loop after 1/FPS seconds
        self.window.after(int(1000/self.FPS), self.game_loop)