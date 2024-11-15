from objects.player import Player
from objects.bullet import Bullet
from objects.mothership import Mothership
import random
import os
class MainGame:
    FPS = 100
    STAR_COUNT = 1000
    STAR_SPEED = 2
    MAX_PLAYER_VELOCITY = 10
    score = 0
    
    enemies = []
    stars = []
    star_coordinates = []
    bullets = []
    pause = False
    player_damage = 10
    #keeps track of the original player damage
    player_damage_original = player_damage
    def set_player_damage(self, amount):
        self.player_damage = amount
        self.player_damage_original = amount
    def check_intersecting(self, rectangle_1_coords, rectangle_1_dimensions, rectangle_2_coords, rectangle_2_dimensions):
        ''' Checks to see if rectangle_1 and rectangle_2 are intersecting based on AABB'''
        if (rectangle_1_coords[0] < rectangle_2_coords[0] + rectangle_2_dimensions[0] and
            rectangle_1_coords[0] + rectangle_1_dimensions[0] > rectangle_2_coords[0] and
            rectangle_1_coords[1] < rectangle_2_coords[1] + rectangle_2_dimensions[1] and
            rectangle_1_coords[1] + rectangle_1_dimensions[1] > rectangle_2_coords[1]):
            return True
        return False
    def normalise(self, x, y):
        '''Returns the normalised version of the vector (x,y) so that it becomes a unit vector'''
        magnitude = (x**2 + y**2)**0.5
        if(magnitude == 0): return [0,0]
        return [x/magnitude, y/magnitude]
    def check_collisions(self):
        player_reference = self.canvas.coords(self.player.sprite)
        #Checks to see if each bullet is intersecting an object
        for bullet in self.bullets:
            bullet_dimensions = [bullet.BULLET_WIDTH, bullet.BULLET_HEIGHT]
            bullet_coords = self.canvas.coords(bullet.sprite)
            for enemy in self.enemies:
                enemy_dimensions = [enemy.WIDTH, enemy.HEIGHT]
                enemy_coords = self.canvas.coords(enemy.sprite)
                #AABB Collision system to detect if the rectangles overlap
                if(self.check_intersecting(enemy_coords, enemy_dimensions, bullet_coords, bullet_dimensions) and not bullet.ignore_enemies):
                    self.canvas.delete(bullet.sprite)
                    self.bullets.remove(bullet)
                    enemy.health -= self.player_damage
                    self.score += 100
                    #if the enemys health is negative, it is deleted
                    if(enemy.health < 0):
                        self.enemies.remove(enemy)
                        self.canvas.delete(enemy.sprite)

    def shoot_bullet(self, x, y):
        self.bullets.append(Bullet(self.window,
                                   self.canvas,
                                   [self.player_coordinates[0] + self.WINDOW_WIDTH/2, self.player_coordinates[1] + self.WINDOW_HEIGHT/2],
                                   [x + self.player_coordinates[0], y + self.player_coordinates[1]],
                                   30, 10, 10))
        pass
    def check_player_state():
        if(self.player.health < 0):
            #WHEN THE PLAYER DIES
            pass
    def handle_keyboard_input(self, event):  
        self.player.move_player(event)      
        if(event.char.lower() == "p"):
            self.pause = not self.pause
        if(event.char.lower() == "l"):
            self.bullets.append(self.enemies[0].shoot_turret(self.player, self.enemies[0].sprite, 35, 20))
        #CHEAT CODES
        if(event.char.lower() == "8"):
            #clears all the bullets
            self.bullets.clear()
        if(event.char.lower() == "9"):
            #Slowdown mode
            if(self.FPS == 100):
                self.FPS = 10
            else:
                self.FPS = 100
            pass
        if(event.char.lower() == "0"):
            #invincibility toggle
            self.player.is_invincible = not self.player.is_invincible
            pass
        if(event.char.lower() == "7"):
            #instant kill
            if(self.player_damage == self.player_damage_original):
                self.player_damage = 100000
            else:
                self.player_damage = self.player_damage_original
        if(event.char.lower() == "6"):
            #kill all enemies
            for enemy in self.enemies:
                self.canvas.delete(enemy.sprite)
            self.enemies.clear()
            
        #BOSS KEY
        if(event.char.lower() == "b"):
            # ----------TO-DO ADD IMAGE IMPLEMENTATION--------------------------
            boss_img = ImageTk.PhotoImage(Image.open("assets/boss_img.png").resize((487, 300)))


            pass
    def handle_mouse_input(self, event):
        #Detects if the left mouse button is pressed
        if(not self.pause):
            if(event.num == 1):
                self.shoot_bullet(event.x, event.y)
    
    def update_stars(self):
        count = 0
        for star in self.stars:
            #places the star at its initial position, and then offsets by the player position
            self.canvas.coords(star, self.star_coordinates[count][0] - self.player_coordinates[0], -self.player_coordinates[1] + self.star_coordinates[count][1], -self.player_coordinates[0] + 5 + self.star_coordinates[count][0], -self.player_coordinates[1] + 5 + self.star_coordinates[count][1])
            count +=1 
                
    def update_entities(self):
        for bullet in self.bullets:
            bullet.update(self.player_coordinates)
        for enemy in self.enemies:
            enemy.update(self.player_coordinates)
            
    def game_loop(self):
        '''Responsible for updating all game objects in the game. It runs at a fixed framerate stated by the constant "FPS"'''
        if(not self.pause):
            #os.system("cls")
            self.player_coordinates = self.player.coordinates
            self.player.update()
            self.update_stars()
            self.check_collisions()
            self.update_entities()
            
        #Updates the game loop after 1/FPS seconds
        self.window.after(int(1000/self.FPS), self.game_loop)
    def __init__(self, window, canvas, level, current_score):
        self.level = level
        self.current_score = current_score
        self.WINDOW_WIDTH = canvas.winfo_reqwidth()
        self.WINDOW_HEIGHT = canvas.winfo_reqheight()
        self.window = window
        self.canvas = canvas
        #Creates stars and distributes them randomly on screen
        for i in range(self.STAR_COUNT):
            x = random.randint(-self.WINDOW_WIDTH * 4, self.WINDOW_WIDTH * 4)
            y = random.randint(-self.WINDOW_HEIGHT * 4, self.WINDOW_HEIGHT * 4)
            #creates a white rectangle as a star, and then places it at a random position (x,y)
            self.stars.append(self.canvas.create_oval(x, y, x+5, y+5, fill="white"))
            #keeps track of the initial position to allow for them to be offset
            self.star_coordinates.append([x, y])
        self.player = Player(self.window, self.canvas, 3)
        #creates the initial mothership
        self.enemies.append(Mothership(self.window, self.canvas))
        self.window.bind("<Key>", self.handle_keyboard_input)
        self.window.bind("<Button>", self.handle_mouse_input)
        self.game_loop()