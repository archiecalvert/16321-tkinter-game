'''
File name: mothership.py
Author: Archie Calvert
Date: 2024-11-20
Description:
    This is the main enemy in the game.
    When it is defeated, the level will end and continue to the next.
'''

import random
from objects.bullet import Bullet


class Mothership():
    '''
    This object is static, and is offset by the players coordinates. Its death
    logic is handled by the main game, but the data on its current state is
    held in this class.
    '''
    WIDTH = 300
    HEIGHT = 100

    def shoot_turret(self, player, speed, size):
        '''
        Shoots a bullet from self.coordinates to player.coordinates

        Args:
            player (Player): the player object where the bullet is travelling
                             towards
            speed (int): the speed that the bullet will travel once fired
            size (int): the size of the bullet to be fired, measured in pixels

        Returns:
            entity (Bullet): a new bullet object that is aimed towards the
                             player's ship
        '''
        turret_no = random.randint(1, 2)
        ship_pos = [0, 0]
        window_width = self.canvas.winfo_reqwidth()
        window_height = self.canvas.winfo_reqheight()
        # choses the side the bullet will fire from (left/right)
        if (turret_no == 1):
            ship_pos[0] = (self.canvas.coords(self.sprite)[0] +
                           30 + player.coordinates[0])
            ship_pos[1] = (self.canvas.coords(self.sprite)[1] +
                           player.coordinates[1] + 50)
        else:
            ship_pos[0] = (self.canvas.coords(self.sprite)[0] +
                           290 + player.coordinates[0])
            ship_pos[1] = (self.canvas.coords(self.sprite)[1] +
                           player.coordinates[1] + 50)
        entity = Bullet(window=self.window,
                        canvas=self.canvas,
                        origin=ship_pos,
                        target=[player.coordinates[0] + window_width/2,
                                player.coordinates[1] + window_height/2],
                        speed=speed,
                        size=size,
                        damage=10,
                        colour="green")
        entity.ignore_enemies = True
        return entity

    def update(self, player_coordinates):
        '''
        Updates the state of the mothership, including its bullet timing
        and screen position

        Args:
            player_coordinates ([float, float]): the world coordinates of
                                                 the player (not its screen
                                                 position, as this is constant)
        '''
        self.bullet_delay -= 1
        if (self.bullet_delay < 0):
            self.bullet_delay = self.bullet_delay_store
        # Moves the ship relative to the player coordinates
        self.canvas.coords(self.sprite,
                           self.coordinates[0] - player_coordinates[0],
                           self.coordinates[1] - player_coordinates[1])

    def __init__(self, window, canvas, health, bullet_delay):
        '''
        Constructor for the Mothership object

        Args:
            window (object): the main tkinter window
            canvas (object): the main tkinter canvas
            health (int): the health that the mothership will spawn in with
            bullet_delay (int): the time in between firing the bullets at
                                the player
        '''
        self.window = window
        self.canvas = canvas
        self.bullet_delay = bullet_delay
        self.bullet_delay_store = bullet_delay
        # Places the ship in the middle, and at the top of the screen
        self.coordinates = [(self.window.winfo_reqwidth() - self.WIDTH)/2, 0]
        self.max_health = health
        self.health = health
        self.sprite = self.canvas.create_image(
            (self.canvas.winfo_reqwidth() - self.WIDTH)/2,
            400 - self.HEIGHT/2,
            image=self.window.mothership_image,
            anchor="nw")
