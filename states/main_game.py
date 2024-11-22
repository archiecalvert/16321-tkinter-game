'''
File name: main_game.py
Author: Archie Calvert
Date: 2024-11-20
Description:
    This file allows for a game object (MainGame) to be instantiated and will
    run in a loop until the game finishes.

    It takes in the main tkinter window and will generate the enemies, player
    and handle keyboard inputs.

    Additionally, the number of enemies increases as higher levels are reached,
    allowing for more dynamic gameplay.
'''

from objects.player import Player
from objects.bullet import Bullet
from objects.enemy import Enemy
from objects.mothership import Mothership
from objects.scoreboard import Scoreboard
from states.game_over import GameOverMenu
from tkinter import Button
import random
import time


class MainGame:
    '''
    Once instantiated, the "game_loop" function will repeatedly execute
    until the game ends. This is where all of the game logic is contained.

    The main input methods "handle_keyboard_input" and "handle_mouse_input"
    are also called here and is binded to the window.

    Cheat Codes:
        0 - Player Invincibility
        9 - Slowdown mode (changes FPS to 10)
        8 - Delete all bullets from the screen
        7 - Instant Kill
        6 - Skip Level (Kills all enemies)

    Key Binds:
        The player inputs can be changed on the main menu, and the other
        keys are:
        P - Pause/Unpause the game
        B - Toggle Boss Key
    '''
    FPS = 100
    STAR_COUNT = 1000
    PLAYER_DAMAGE = 10
    # tracks the original player damage when instant kill is activated
    PLAYER_DAMAGE_ORIGINAL = PLAYER_DAMAGE

    def get_mouse_binds(self):
        '''Gets the players mouse bind from "data/bindings.txt".'''
        bindings_file = open("data/bindings.txt", "r")
        data = []
        for line in bindings_file:
            data.append(line.strip())
        bindings_file.close()
        if data[4] == "left":
            self.shoot_bind = 1
        else:
            # value for the right click on the mouse
            self.shoot_bind = 3

    def quit_to_menu(self):
        '''
        Completely clears the canvas of buttons, shapes and images,
        and then will create a new instance of the Main Menu class
        '''
        self.game_state = "death"
        if self.scoreboard is not None:
            self.scoreboard.destroy()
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
        '''
        When called, this will save the current state of the game, where it
        will keep track of:
            - The current level
            - The current score
            - The current number of lives

        This data is stored in the "save.txt" file and can be reloaded at any
        point.
        '''
        save_file = open("data/save.txt", "w")
        save_file.write(f"{self.level}, {self.score}, {self.lives}")
        save_file.close()

    def open_save_menu(self):
        from states.save_menu import SaveMenu
        SaveMenu(self.window, self.level, self.score, self.lives)

    def toggle_pause_graphics(self):
        '''
        Helper function for the pause functionality. It will hide/load the
        graphics for the menu
        '''
        if self.game_state == "death":
            return
        if self.pause:
            self.pause_graphics_active = True
            self.pause_title = self.canvas.create_image(
                self.WINDOW_WIDTH / 2,
                200,
                image=self.window.paused_title,
                anchor="center")
            self.main_menu_button = Button(self.canvas,
                                           image=self.window.main_menu_btn_img,
                                           command=self.quit_to_menu)
            self.main_menu_button.place(x=self.WINDOW_WIDTH / 2 + 50, y=400)
            self.save_button = Button(self.canvas,
                                      image=self.window.save_btn_img,
                                      command=lambda: self.open_save_menu())
            self.save_button.place(x=self.WINDOW_WIDTH / 2 - 300, y=400)
        else:
            if self.pause_title is not None:
                self.canvas.delete(self.pause_title)
                self.main_menu_button.destroy()
                self.save_button.destroy()
                self.pause_graphics_active = False

    def check_intersecting(
            self, rectangle_1_coords, rectangle_1_dimensions,
            rectangle_2_coords, rectangle_2_dimensions):
        '''
        Checks to see if rectangle_1 and rectangle_2 are intersecting based
        on the AABB method.
        Coordinates are in terms of screen position, not world position

        Args:
            rectangle_1_coords ([float, float]): the screen coordinates of
                                                 rectangle 1
            rectangle_1_dimensions ([float, float]): the physical dimensions
                                                     of rectangle
                                                     1 measured in pixels
            rectangle_2_coords ([float, float]): the screen coordinates
                                                 of rectangle 2
            rectangle_2_dimensions ([float, float]): the physical dimensions of
                                                     rectangle 2 measured in
                                                     pixels
        '''
        rectangle_1 = [
            rectangle_1_coords[0],
            rectangle_1_coords[1],
            rectangle_1_coords[0] + rectangle_1_dimensions[0],
            rectangle_1_coords[1] + rectangle_1_dimensions[1]
        ]
        rectangle_2 = [
            rectangle_2_coords[0],
            rectangle_2_coords[1],
            rectangle_2_coords[0] + rectangle_2_dimensions[0],
            rectangle_2_coords[1] + rectangle_2_dimensions[1]
        ]

        if (rectangle_1[0] < rectangle_2[2] and
            rectangle_1[2] > rectangle_2[0] and
            rectangle_1[1] < rectangle_2[3] and
                rectangle_1[3] > rectangle_2[1]):
            return True
        else:
            return False

    def normalise(self, x, y):
        '''
        Returns the normalised version of the vector (x,y) so that it becomes a
        unit vector.

        Args:
            x (float): the x component of the vector
            y (float): the y component of the vector

        Returns:
            [float, float]: the normalized version of the vector, where it
                            will be a unit vector.
        '''
        # Uses pythagoras to get the size of the vector
        magnitude = (x**2 + y**2)**0.5
        # Avoids division by zero error
        if magnitude == 0:
            return [0, 0]
        return [x / magnitude, y / magnitude]

    def check_collisions(self):
        '''
        Checks to see if any bullets are colliding with the player
        or enemies
        '''
        # Checks to see if each bullet is intersecting an object
        for bullet in self.bullets:
            # Cleans up the list in case any bullets weren't properly removed
            if bullet is None:
                self.bullets.remove(bullet)
                break
            bullet_dimensions = [bullet.BULLET_WIDTH, bullet.BULLET_HEIGHT]
            bullet_coords = self.canvas.coords(bullet.sprite)
            for enemy in self.enemies:
                enemy_dimensions = [enemy.WIDTH, enemy.HEIGHT]
                enemy_coords = self.canvas.coords(enemy.sprite)
                # When the two objects are colliding (bullet and enemy)
                if (self.check_intersecting(enemy_coords,
                                            enemy_dimensions,
                                            bullet_coords,
                                            bullet_dimensions) and
                        not bullet.ignore_enemies):
                    self.canvas.delete(bullet.sprite)
                    # Avoids an error that slows down the game.
                    try:
                        self.bullets.remove(bullet)
                    except Exception:
                        pass
                    enemy.health -= self.PLAYER_DAMAGE
                    self.score += 100
                    # if the enemys health is negative, it is deleted and
                    # removed from the "enemies" list
                    if enemy.health <= 0:
                        self.enemies.remove(enemy)
                        self.canvas.delete(enemy.sprite)
                        if enemy == self.mothership:
                            self.canvas.delete(self.mothership.sprite)
                            self.mothership = None
            # Checks to see if enemy bullets are colliding with the player
            if (self.check_intersecting(bullet_coords,
                                        bullet_dimensions,
                                        [
                                            self.WINDOW_WIDTH / 2,
                                            self.WINDOW_HEIGHT / 2
                                        ],
                                        [
                                            self.player.PLAYER_WIDTH,
                                            self.player.PLAYER_HEIGHT
                                        ])):
                if (bullet.ignore_enemies and not self.player.is_invincible):
                    self.player.health -= bullet.damage

    def shoot_bullet(self, x, y):
        '''
        Shoots a bullet from the players position(centre screen), and fires it
        towards the world position of (x,y) where x,y are screen coodinates

        Args:
            x (float): the x position of the target in screen coordinates
            y (float): the y position of the target in screen coordinates
        '''
        self.bullets.append(
            Bullet(
                window=self.window,
                canvas=self.canvas,
                origin=[self.player.coordinates[0] + self.WINDOW_WIDTH / 2,
                        self.player.coordinates[1] + self.WINDOW_HEIGHT / 2],
                target=[x + self.player.coordinates[0],
                        y + self.player.coordinates[1]],
                speed=30,
                size=10,
                damage=10,
                colour="yellow"))

    def check_player_state(self):
        '''Updates the current state of the player'''
        if self.player is None:
            return
        if self.player.health <= 0:
            self.player.health = 0
            # WHEN THE PLAYER DIES
            self.pause = True
            self.game_state = "death"
            game_over_text = self.canvas.create_image(
                self.WINDOW_WIDTH / 2,
                self.WINDOW_HEIGHT / 2,
                image=self.window.game_over_image,
                anchor="center")
            self.canvas.update()
            self.window.unbind("<Key>")
            self.window.unbind("<Button>")
            # Waits 3 seconds with the game over text, then continues
            time.sleep(3)
            self.canvas.delete(game_over_text)
            self.canvas.delete("all")
            self.scoreboard.destroy()
            self.lives -= 1
            if self.lives <= 0:
                GameOverMenu(self.window,
                             self.canvas,
                             self.score,
                             self.level)
            else:
                MainGame(self.window,
                         self.canvas,
                         self.level,
                         self.score,
                         self.lives)

    def handle_keyboard_input(self, event):
        '''
        The main keyboard input function for the game. This function also calls
        other key functions that require the keyboard data.

        Args:
            event (Array): the event object generated by Tkinter's
                           keyboard input functions
        '''
        if self.player is None or self.game_state == "death":
            return
        self.player.move_player(event)
        self.game_state = "in_game"
        if event.char.lower() == "p" and self.boss_key_state is False:
            self.pause = not self.pause
            self.toggle_pause_graphics()
        # CHEAT CODES
        if event.char.lower() == "8":
            # clears all the bullets
            for bullet in self.bullets:
                self.canvas.delete(bullet.sprite)
            self.bullets.clear()
        if event.char.lower() == "9":
            # Slowdown mode
            if self.FPS == 100:
                self.FPS = 10
            else:
                self.FPS = 100
        if event.char.lower() == "0":
            # invincibility toggle
            self.player.is_invincible = not self.player.is_invincible
        if event.char.lower() == "7":
            # instant kill
            if self.PLAYER_DAMAGE == self.PLAYER_DAMAGE_ORIGINAL:
                self.PLAYER_DAMAGE = 100000
            else:
                self.PLAYER_DAMAGE = self.PLAYER_DAMAGE_ORIGINAL
        if event.char.lower() == "6":
            # kill all enemies
            for enemy in self.enemies:
                self.canvas.delete(enemy.sprite)
            self.enemies.clear()
            self.mothership = None
        # BOSS KEY
        if event.char.lower() == "b":
            if not self.pause_graphics_active:
                if not self.boss_key_state:
                    # when the boss key is toggled on
                    self.boss_key_state = True
                    self.scoreboard.hide_graphics()
                    self.pause = True
                    self.boss_key_image = self.canvas.create_image(
                        0, 0, image=self.window.boss_key_img, anchor="nw")

                    self.canvas.tag_raise(self.boss_key_image)
                else:
                    # when the boss key is toggled off
                    self.toggle_pause_graphics()
                    self.scoreboard.show_graphics()
                    self.pause = True
                    self.boss_key_state = False
                    self.canvas.delete(self.boss_key_image)

    def handle_mouse_input(self, event):
        '''
        The main event handler for the mouse

        Args:
            event (Array): the event object generated by Tkinter's mouse input
                           functions
        '''
        # Detects if the mouse button for shooting is pressed
        if (not self.pause and self.game_state != "begin"):
            if event.num == self.shoot_bind:
                self.shoot_bullet(event.x, event.y)

    def update_stars(self):
        '''Moves the stars relative to the players world position'''
        count = 0
        for star in self.stars:
            # places the star at its initial position, and then offsets by the
            # player position
            self.canvas.coords(
                star,
                self.star_coordinates[count][0] -
                self.player.coordinates[0],
                self.star_coordinates[count][1] -
                self.player.coordinates[1],
                self.star_coordinates[count][0] -
                self.player.coordinates[0] +
                5,
                self.star_coordinates[count][1] -
                self.player.coordinates[1] +
                5)
            count += 1

    def reset_game(self):
        '''
        Resets the game by clearing the screen and creating a
        new instance of this class at the next level
        '''
        # WHEN THE LEVEL IS COMPLETE
        self.game_state = "level_success"
        self.pause = True
        level_complete = self.canvas.create_image(
            self.WINDOW_WIDTH / 2,
            self.WINDOW_HEIGHT / 2,
            image=self.window.level_complete_image,
            anchor="center")
        self.window.update()
        # Shows the level complete text for 3 seconds, then continues
        self.canvas.after(3000, self.canvas.delete(level_complete))
        if self.scoreboard is not None:
            self.scoreboard.destroy()
        self.player = None
        self.scoreboard = None
        self.enemies.clear()
        self.bullets.clear()
        self.star_coordinates.clear()
        self.stars.clear()
        self.mothership = None
        self.canvas.delete("all")
        MainGame(
            self.window,
            self.canvas,
            self.level + 1,
            self.score,
            self.lives)

    def update_entities(self):
        '''
        Calls the update function for the enemies,
        player, and the mothership
        '''
        if self.mothership is not None:
            self.mothership.update(self.player.coordinates)
        # Deletes bullets that are off screen to improve performance
        for bullet in self.bullets:
            bullet.update(self.player.coordinates)
            # checks the bounds of the screen
            if (self.canvas.coords(bullet.sprite)[0] < -self.WINDOW_WIDTH or
               self.canvas.coords(bullet.sprite)[0] > self.WINDOW_WIDTH or
               self.canvas.coords(bullet.sprite)[1] < -self.WINDOW_HEIGHT or
               self.canvas.coords(bullet.sprite)[1] > self.WINDOW_HEIGHT):
                self.bullets.remove(bullet)
                self.canvas.delete(bullet.sprite)
        for enemy in self.enemies:
            enemy.update(self.player.coordinates)
            # allows for the enmy to shoot
            if (enemy is not None and enemy.bullet_delay <=
                    0 and self.game_state == "in_game"):
                self.bullets.append(enemy.shoot_turret(self.player, 20, 20))
        # allows for the mothership to shoot
        if (self.mothership is not None and self.mothership.bullet_delay <=
                0 and self.game_state == "in_game"):
            self.bullets.append(
                self.mothership.shoot_turret(
                    self.player, 35, 20))
        # when the level is complete (the mothership dies)
        if self.mothership is None:
            self.scoreboard.update_values(canvas=self.canvas,
                                          player_health=self.player.health,
                                          score=self.score,
                                          level=self.level,
                                          mothership_health=0,
                                          lives=self.lives)
            self.reset_game()

    def create_entities(self):
        '''
        Called when the game has been reset/created. Completely resets
        every single entity in the game
        '''
        self.game_state = "begin"
        self.player = Player(window=self.window, canvas=self.canvas)
        self.player.coordinates = [0, 0]
        self.player.acceleration = [0, 0]
        self.player.velocity = [0, 0]
        self.enemies = []
        self.bullets = []
        self.mothership = Mothership(window=self.window,
                                     canvas=self.canvas,
                                     health=100 * self.level,
                                     bullet_delay=int(20))
        self.enemies.append(self.mothership)
        # The amount of enemies is directly linked to the current level in the
        # game, with a maximum of 15
        enemy_count = self.level
        if enemy_count > 15:
            enemy_count = 15
        for i in range(enemy_count):
            self.enemies.append(Enemy(window=self.window,
                                      canvas=self.canvas,
                                      health=50,
                                      origin=[
                                          random.randint(-300, 300),
                                          self.mothership.coordinates[1]
                                          ],
                                      player=self.player))

    def game_loop(self):
        '''
        Responsible for updating all game objects in the game. It
        runs at a fixed framerate stated by the constant "FPS"
        '''
        self.check_player_state()
        if (not self.pause and (self.game_state != "level_success" or
                                self.game_state != "death")):
            self.player.update()
            self.update_stars()
            self.check_collisions()
            self.update_entities()
            if self.scoreboard is not None:
                self.scoreboard.update_values(
                    canvas=self.canvas,
                    player_health=self.player.health,
                    score=self.score,
                    level=self.level,
                    mothership_health=self.mothership.health,
                    lives=self.lives)
        # Updates the game loop after 1/FPS seconds
        # if statement stops updating the object when the player dies, improves
        # performance
        if self.game_state == "death":
            return
        self.window.after(int((1000) / self.FPS), self.game_loop)

    def __init__(self, window, canvas, level, current_score, lives):
        '''
        The constructor for the MainGame class

        Args:
            window (object): the main tkinter window object
                             which holds the canvas
            canvas (object): the main tkinter canvas where
                             all of the game will be drawn
            level (int): the level that will be loaded when
                         the MainGame class is
                         instantiated
            current_score (int): the current score that will
                                 be loaded when the MainGame
                                 class is instantiated
            lives (int): the number of lives the player has
                         at the start of the game
        '''
        self.enemies = []
        self.stars = []
        self.star_coordinates = []
        self.bullets = []
        self.pause = False
        self.boss_key_state = False
        self.level = level
        self.lives = lives
        self.score = current_score
        self.WINDOW_WIDTH = canvas.winfo_reqwidth()
        self.WINDOW_HEIGHT = canvas.winfo_reqheight()
        self.window = window
        self.canvas = canvas
        self.canvas.delete("all")
        self.get_mouse_binds()
        self.pause_title = None
        self.save_button = None
        self.pause_graphics_active = False
        self.main_menu_button = None
        # Creates stars and distributes them randomly on screen
        for i in range(self.STAR_COUNT):
            x = random.randint(-self.WINDOW_WIDTH * 4, self.WINDOW_WIDTH * 4)
            y = random.randint(-self.WINDOW_HEIGHT * 4, self.WINDOW_HEIGHT * 4)
            # creates a white oval as a star, and then places it at a random
            # position (x,y)
            self.stars.append(
                self.canvas.create_oval(
                    x, y, x + 5, y + 5, fill="white"))
            # keeps track of the initial position to allow for them to be
            # offset
            self.star_coordinates.append([x, y])
        self.create_entities()
        self.scoreboard = Scoreboard(
            canvas=self.canvas,
            player_health=self.player.health,
            score=self.score,
            level=self.level,
            max_mothership_health=self.mothership.health,
            lives=self.lives)
        self.window.bind("<Key>", self.handle_keyboard_input)
        self.window.bind("<Button>", self.handle_mouse_input)
        self.game_loop()
