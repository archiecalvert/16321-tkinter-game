'''
File name: enemy.py
Author: Archie Calvert
Date: 2024-11-20
Description:
    This file holds the class for the minion enemies.
    They follow the player around the screen and fire repeatedly at them.

    In addition to this, the amount of enemies spawned is linked to the
    current level the user is on, icreasing difficulty.
'''

import random
from objects.bullet import Bullet


class Enemy:
    '''
    The number of enemies spawned is equal to the level number, with a
    maximum cap at 15 enemies. Their acceleration change is random
    to improve how dynamic their movements are.
    '''
    MAX_VELOCITY = 10
    WIDTH = 50
    HEIGHT = 50

    def normalise(self, x, y):
        '''
        Returns the normalised version of the vector (x,y) so that it
        becomes a unit vector.

        Args:
            x (float): the x component of the vector
            y (float): the y component of the vector

        Returns:
            [float, float] : the normalized version of the vector, where
                             it will be a unit vector.
        '''
        # Uses pythagoras to get the size of the vector
        magnitude = (x**2 + y**2)**0.5
        # Avoids division by zero error
        if (magnitude == 0):
            return [0, 0]
        return [x/magnitude, y/magnitude]

    def shoot_turret(self, player, speed, size):
        '''Creates a bullet directed at the player

        Args:
            player (object): the player object in the game
            speed (int): the speed in which the bullet will travel once fired
            size (int): the size the bullet will spawn, measured in pixels

        Returns:
            entity (object): the bullet object that is aimed at the player
        '''
        # The ships position in the world (offset by the players)
        ship_pos = [self.canvas.coords(self.sprite)[0] +
                    self.player.coordinates[0],
                    self.canvas.coords(self.sprite)[1] +
                    self.player.coordinates[1]]
        window_width = self.canvas.winfo_reqwidth()
        window_height = self.canvas.winfo_reqheight()
        entity = Bullet(window=self.window,
                        canvas=self.canvas,
                        origin=ship_pos,
                        target=[player.coordinates[0] + window_width/2,
                                player.coordinates[1] + window_height/2],
                        speed=speed,
                        size=size,
                        damage=5,
                        colour="green")
        entity.ignore_enemies = True
        return entity

    def move_self(self):
        '''
        Function that determines where the enemy should end up after the
        function has been executed.

        It determines this by checking where it is positioned relative to
        the players position (e.g, if it's above, then it should go down)

        The acceleration change is determined by a random number which
        stops enemies bunching up, and makes some enemies harder to shoot.

        This also makes use of acceleration which provides the enemy with
        fluid movement, rather than just a position.
        '''
        # using acceleration makes the movement more floaty
        player_screen_coordinates = self.canvas.coords(self.player.sprite)
        self_screen_coordinates = self.canvas.coords(self.sprite)
        # checks to see if the enemy is left of the player
        if (self_screen_coordinates[0] < player_screen_coordinates[0]):
            self.acceleration[0] = self.acceleration_change
        # checks to see if the enemy is below the player
        if (self_screen_coordinates[1] < player_screen_coordinates[1]):
            self.acceleration[1] = self.acceleration_change
        # checks to see if the enemy is right of the player
        if (self_screen_coordinates[0] > player_screen_coordinates[0]):
            self.acceleration[0] = -self.acceleration_change
        # checks to see if the enemy is above the player
        if (self_screen_coordinates[1] > player_screen_coordinates[1]):
            self.acceleration[1] = -self.acceleration_change

        self.velocity[0] += self.acceleration[0]
        self.velocity[1] += self.acceleration[1]

        # Normalised for constant magnitude on diagonals
        self.velocity = self.normalise(self.velocity[0], self.velocity[1])
        self.velocity[0] *= self.MAX_VELOCITY
        self.velocity[1] *= self.MAX_VELOCITY

        # updates the players world position
        self.coordinates[0] += self.velocity[0]
        self.coordinates[1] += self.velocity[1]
        # Updates the enemies position based on its world position
        self.canvas.coords(self.sprite,
                           self.coordinates[0] - self.player.coordinates[0],
                           self.coordinates[1] - self.player.coordinates[1])

    def update(self, *args):
        '''
        Function that updates the enemy's position and updates whether it
        can shoot
        '''
        self.bullet_delay -= 1
        if (self.bullet_delay < 0):
            self.bullet_delay = self.bullet_delay_store
        self.move_self()

    def __init__(self, window, canvas, health, origin, player):
        '''The constructor for the "Enemy" object

        Args:
            window (object): the main tkinter window
            canvas (object): the main canvas to draw the enemy to
            health (int): the health the enemy spawns in with
            origin ([float, float]): the position where the enemy will spawn
                                     in (measured in world coordinates)
            player (object): the main player object
        '''
        self.acceleration_change = random.randint(1, 5)/10
        self.bullet_delay = self.bullet_delay_store = random.randint(50, 100)
        self.canvas = canvas
        self.window = window
        self.health = health
        self.player = player
        self.coordinates = origin
        self.acceleration = [0, 0]
        self.velocity = [0, 0]
        self.sprite = canvas.create_image(origin[0],
                                          origin[1],
                                          image=self.window.ufo,
                                          anchor="center")
        self.canvas.pack()
