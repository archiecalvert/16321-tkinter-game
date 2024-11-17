from objects.player import Player
from objects.bullet import Bullet
from objects.enemy import Enemy
from objects.mothership import Mothership
from objects.scoreboard import Scoreboard
from states.game_over import GameOverMenu
from tkinter import Button
import random
import os
import time
class MainGame:
    FPS = 100
    STAR_COUNT = 1000
    STAR_SPEED = 2
    MAX_PLAYER_VELOCITY = 10
    score = 0
    count = 0
    enemies = []
    stars = []
    star_coordinates = []
    bullets = []
    pause = False
    boss_key_state = False
    game_state = "begin"
    player_damage = 10
    #keeps track of the original player damage
    player_damage_original = player_damage
    def get_mouse_binds(self):
        bindings_file = open("data/bindings.txt", "r")
        data = []
        for line in bindings_file:
            data.append(line.strip())
        bindings_file.close()
        if(data[4] == "left"):
            self.shoot_bind = 1
        else:
            self.shoot_bind = 3
    def quit_to_menu(self):
        self.game_state = "death"
        if(self.scoreboard is not None): self.scoreboard.destroy()
        self.pause = True
        self.main_menu_button.destroy()
        self.save_button.destroy()
        self.player = None
        self.scoreboard = None
        self.enemies.clear()
        self.bullets.clear()
        self.star_coordinates.clear()
        self.stars.clear()
        self.mothership = None
        self.canvas.delete("all")
        self.window.unbind("<Key>")
        self.window.unbind("<Button>")
        from states.main_menu import MainMenu
        MainMenu(self.window, self.canvas)
    def write_save(self):
        save_file = open("data/save.txt", "w")
        save_file.write(f"{self.level},{self.score}")
        save_file.close()
    def save_and_quit(self):
        self.write_save()
        self.quit_to_menu()
    def toggle_pause_graphics(self):
        if(self.game_state == "death"): return
        if(self.pause):
            self.pause_title = self.canvas.create_image(self.WINDOW_WIDTH/2,
                                                        200,
                                                        image=self.window.paused_title,
                                                        anchor="center")
            self.main_menu_button = Button(self.canvas, image=self.window.main_menu_btn_img, command=self.quit_to_menu)
            self.main_menu_button.place(x=self.WINDOW_WIDTH/2 + 50, y=400)
            self.save_button = Button(self.canvas,
                                      image=self.window.save_btn_img,
                                      command = self.write_save)
            self.save_button.place(x=self.WINDOW_WIDTH/2 - 300, y=400)
        else:
            self.canvas.delete(self.pause_title)
            self.main_menu_button.destroy()
            self.save_button.destroy()
    def set_player_damage(self, amount):
        self.player_damage = amount
        self.player_damage_original = amount
    def check_intersecting(self, rectangle_1_coords, rectangle_1_dimensions, rectangle_2_coords, rectangle_2_dimensions):
        ''' Checks to see if rectangle_1 and rectangle_2 are intersecting based on the AABB method.
            Coordinates are in terms of screen position, not world position'''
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
        '''Checks to see if any bullets are colliding with the player or enemies'''
        player_reference = self.canvas.coords(self.player.sprite)
        #Checks to see if each bullet is intersecting an object
        for bullet in self.bullets:
            if(bullet is None): 
                self.bullets.remove(bullet)
                break
            bullet_dimensions = [bullet.BULLET_WIDTH, bullet.BULLET_HEIGHT]
            bullet_coords = self.canvas.coords(bullet.sprite)
            for enemy in self.enemies:
                enemy_dimensions = [enemy.WIDTH, enemy.HEIGHT]
                enemy_coords = self.canvas.coords(enemy.sprite)
                #AABB Collision system to detect if the rectangles overlap
                if(self.check_intersecting(enemy_coords,
                                           enemy_dimensions,
                                           bullet_coords,
                                           bullet_dimensions) and not bullet.ignore_enemies):
                    self.canvas.delete(bullet.sprite)
                    try: self.bullets.remove(bullet)
                    except: pass
                    enemy.health -= self.player_damage
                    self.score += 100
                    #if the enemys health is negative, it is deleted
                    if(enemy.health < 0):
                        self.enemies.remove(enemy)
                        self.canvas.delete(enemy.sprite)
                        if(enemy == self.mothership):
                            self.canvas.delete(self.mothership.sprite)
                            self.mothership = None
            #Checks to see if enemy bullets are colliding with the player
            if(self.check_intersecting(bullet_coords,
                                       bullet_dimensions,
                                       [self.WINDOW_WIDTH/2, self.WINDOW_HEIGHT/2],
                                       [self.player.PLAYER_WIDTH, self.player.PLAYER_HEIGHT])):
                if(bullet.ignore_enemies and not self.player.is_invincible):
                    self.player.health -= bullet.damage
    def shoot_bullet(self, x, y):
        '''Shoots a bullet from the players position(centre screen), and fires it towards the world position of (x,y) where x,y are screen coodinates'''
        self.bullets.append(Bullet(self.window,
                                   self.canvas,
                                   [self.player.coordinates[0] + self.WINDOW_WIDTH/2, self.player.coordinates[1] + self.WINDOW_HEIGHT/2],
                                   [x + self.player.coordinates[0], y + self.player.coordinates[1]],
                                   30, 10, 10,
                                    colour = "yellow"))
        pass
    def check_player_state(self):
        '''Updates the current state of the player'''
        if(self.player is None): return
        if(self.player.health < 0):
            #WHEN THE PLAYER DIES
            self.pause = True
            self.game_state = "death"
            game_over_text = self.canvas.create_image(self.WINDOW_WIDTH/2,
                                                  self.WINDOW_HEIGHT/2, 
                                                  image=self.window.game_over_image,
                                                  anchor="center")
            self.canvas.update()
            #Waits 3 seconds with the game over text, then continues
            self.window.unbind("<Key>")
            self.window.unbind("<Button>")
            time.sleep(3)
            self.canvas.delete(game_over_text)
            self.canvas.delete("all")
            self.scoreboard.destroy()
            GameOverMenu(self.window, self.canvas, self.score, self.level)
            pass
    def handle_keyboard_input(self, event):
        print(event)
        if(self.player is None or self.game_state == "death"): return
        self.game_state = "in_game"
        self.player.move_player(event)      
        if(event.char.lower() == "p"):
            self.pause = not self.pause
            self.toggle_pause_graphics()
        #CHEAT CODES
        if(event.char.lower() == "8"):
            #clears all the bullets
            for bullet in self.bullets:
                self.canvas.delete(bullet.sprite)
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
            self.mothership = None
            
        #BOSS KEY
        if(event.char.lower() == "b"):
            if(self.boss_key_state == False):
                #when the boss key is toggled on
                self.boss_key_state = True
                self.pause = True
                self.boss_key_image = self.canvas.create_image(0,0, image=self.window.boss_key_img, anchor="nw")
            else:
                #when the boss key is toggled off
                self.pause = True
                self.boss_key_state = False
                self.canvas.delete(self.boss_key_image)
    def handle_mouse_input(self, event):
        print(event)
        #Detects if the left mouse button is pressed
        if(not self.pause):
            if(event.num == self.shoot_bind):
                self.shoot_bullet(event.x, event.y)
    
    def update_stars(self):
        count = 0
        for star in self.stars:
            #places the star at its initial position, and then offsets by the player position
            self.canvas.coords(star,
                               self.star_coordinates[count][0] - self.player.coordinates[0],
                               -self.player.coordinates[1] + self.star_coordinates[count][1],
                               -self.player.coordinates[0] + 5 + self.star_coordinates[count][0],
                               -self.player.coordinates[1] + 5 + self.star_coordinates[count][1])
            count +=1 
    def reset_game(self):
        #WHEN THE LEVEL IS COMPLETE
        self.game_state = "level_success"
        self.pause = True
        level_complete = self.canvas.create_image(self.WINDOW_WIDTH/2,
                                                  self.WINDOW_HEIGHT/2, 
                                                  image=self.window.level_complete_image,
                                                  anchor="center")
        self.window.update()
        #Shows the level complete text for 3 seconds, then continues
        self.canvas.after(3000, self.canvas.delete(level_complete))
        if(self.scoreboard is not None): self.scoreboard.destroy()
        self.player = None
        self.scoreboard = None
        self.enemies.clear()
        self.bullets.clear()
        self.star_coordinates.clear()
        self.stars.clear()
        self.mothership = None
        self.canvas.delete("all")
        MainGame(self.window, self.canvas, self.level + 1, self.score)
    def update_entities(self):
        if(self.mothership is not None): self.mothership.update(self.player.coordinates)
        #Deletes bullets that are off screen to improve performance
        for bullet in self.bullets:
            bullet.update(self.player.coordinates)
            #checks the bounds of the screen
            if(self.canvas.coords(bullet.sprite)[0] < -self.WINDOW_WIDTH
               or self.canvas.coords(bullet.sprite)[0] > self.WINDOW_WIDTH
               or self.canvas.coords(bullet.sprite)[1] < -self.WINDOW_HEIGHT
               or self.canvas.coords(bullet.sprite)[1] > self.WINDOW_HEIGHT):
                self.bullets.remove(bullet)
                self.canvas.delete(bullet.sprite)
        for enemy in self.enemies:
            enemy.update(self.player.coordinates)
            #allows for the enmy to shoot
            if(enemy is not None and enemy.bullet_delay <= 0 and self.game_state == "in_game"):
                self.bullets.append(enemy.shoot_turret(self.player, enemy.sprite, 20, 20))
        #allows for the mothership to shoot
        if(self.mothership is not None and self.mothership.bullet_delay <= 0 and self.game_state == "in_game"):
            self.bullets.append(self.mothership.shoot_turret(self.player, self.mothership.sprite, 35, 20))
        #when the level is complete (the mothership dies)
        if(self.mothership is None):
            self.reset_game()
            
    def create_entities(self):
        self.player = Player(self.window, self.canvas, 3)
        self.player.coordinates = [0,0]
        self.player.acceleration = [0,0]
        self.player.velocity = [0,0]
        self.enemies = []
        self.bullets = []
        self.mothership = Mothership(self.window,
                                     self.canvas,
                                     health=100*self.level,
                                     bullet_delay=int(20))
        self.enemies.append(self.mothership)
        enemy_count = self.level
        if(enemy_count > 15): enemy_count = 15
        for i in range(enemy_count):
            self.enemies.append(Enemy(self.window, self.canvas, 50, 10, [random.randint(-300, 300),self.mothership.coordinates[1]], self.player))
        
    def game_loop(self):
        '''Responsible for updating all game objects in the game. It runs at a fixed framerate stated by the constant "FPS"'''
        self.check_player_state()
        if(not self.pause and (self.game_state != "level_success"or self.game_state != "death")):            
            self.player.update()
            self.update_stars()
            self.check_collisions()
            self.update_entities()
            if(self.scoreboard is not None): 
                self.scoreboard.update_values(self.canvas, self.player.health, self.score, self.level)
        #Updates the game loop after 1/FPS seconds
        #if statement stops updating the object when the player dies
        if(self.game_state == "death"): return
        self.window.after(int((1000)/self.FPS), self.game_loop)
    def __init__(self, window, canvas, level, current_score):
        self.level = level
        self.score = current_score
        self.WINDOW_WIDTH = canvas.winfo_reqwidth()
        self.WINDOW_HEIGHT = canvas.winfo_reqheight()
        self.window = window
        self.canvas = canvas
        self.canvas.delete("all")
        self.get_mouse_binds()
        #Creates stars and distributes them randomly on screen
        for i in range(self.STAR_COUNT):
            x = random.randint(-self.WINDOW_WIDTH * 4, self.WINDOW_WIDTH * 4)
            y = random.randint(-self.WINDOW_HEIGHT * 4, self.WINDOW_HEIGHT * 4)
            #creates a white rectangle as a star, and then places it at a random position (x,y)
            self.stars.append(self.canvas.create_oval(x, y, x+5, y+5, fill="white"))
            #keeps track of the initial position to allow for them to be offset
            self.star_coordinates.append([x, y])
        self.create_entities()
        self.scoreboard = Scoreboard(self.canvas, self.player.health, self.score, self.level)
        self.window.bind("<Key>", self.handle_keyboard_input)
        self.window.bind("<Button>", self.handle_mouse_input)
        self.game_loop()