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


class Bullet:
    '''
    The bullet can be instantiated from anywhere in the world, and
    will travel from "origin" to "target". The size of the bullet
    can be changed when instantiated.
    '''
    BULLET_WIDTH = 5
    BULLET_HEIGHT = 5

    def normalise(self, x, y):
        '''
        Returns the normalised version of the vector (x,y) so that it
        becomes a unit vector.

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
        if (magnitude == 0):
            return [0, 0]
        return [x/magnitude, y/magnitude]

    def update(self, player_coordinates):
        '''
        Updates the screen position of the bullet relative to the world
        position of the player.

        Args:
            player_coordinates ([float, float]): the world position of the
                                                 player which will offset the
                                                 position of the bullet
        '''
        self.position[0] -= self.direction[0]*self.bullet_speed
        self.position[1] -= self.direction[1]*self.bullet_speed
        # offsets the position by the players coordinates
        self.canvas.coords(
            self.sprite,
            self.position[0] - player_coordinates[0],
            self.position[1] - player_coordinates[1],
            self.position[0] + self.BULLET_WIDTH - player_coordinates[0],
            self.position[1] + self.BULLET_HEIGHT - player_coordinates[1])

    def __init__(
            self, window, canvas, origin, target, speed, size, damage, colour):
        '''
        Origin and target are in terms of world position, not screen position

        Args:
            window (object): the main tkinter game window
            canvas (object): the main tkiner canvas to draw the bullet to
            origin ([float, float]): the world position to create the bullet
            target ([float, float]): the world position to where the bullet
                                     will travel
            speed (int): the maximum speed of the bullet
            size (int): the size of the bullet object measured in pixels
            damage (int): how much damage the bullet can do upon impact
            colour (string): the colour that the bullet shape is drawn/filled
                             in with
        '''
        self.canvas = canvas
        self.window = window
        self.WINDOW_HEIGHT = canvas.winfo_reqheight()
        self.WINDOW_WIDTH = canvas.winfo_reqwidth()
        self.BULLET_WIDTH = size
        self.BULLET_HEIGHT = size
        self.bullet_speed = speed
        self.ignore_enemies = False
        self.damage = damage
        self.direction = [0, 0]
        self.position = [0, 0]
        # calculates a direction vector between "origin" and "target"
        self.direction[0] = origin[0] - target[0]
        self.direction[1] = origin[1] - target[1]
        # normalises the vector so that the magnitude can be constant
        self.direction = self.normalise(self.direction[0], self.direction[1])
        # sets the bullets starting position to where it was fired from
        self.position = origin
        # Places the rectangle initially offscreen to avoid visual glitches
        self.sprite = self.canvas.create_oval(-self.BULLET_WIDTH,
                                              -self.BULLET_HEIGHT,
                                              0,
                                              0,
                                              fill=colour)
