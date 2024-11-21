'''
File name: player.py
Author: Archie Calvert
Date: 2024-11-20
Description:
    This file is the Player object. It is always in the middle of the
    screen when in game, and holds a variable for its world coordinates.

    The world coordinates variable is used throughout the program to
    offset every other asset in game.
'''


class Player:
    '''
    The player will update itself every single frame in the MainGame
    class.
    '''
    MAX_PLAYER_VELOCITY = 10
    PLAYER_WIDTH = 20
    PLAYER_HEIGHT = 20

    def get_bindings(self):
        '''
        Gets the key bindings from the "bindings.txt" file and stores
        them in their respective variables
        '''
        bindings_file = open("data/bindings.txt", "r")
        data = []
        for line in bindings_file:
            data.append(line.strip())
        bindings_file.close()
        self.up_key = data[0]
        self.down_key = data[1]
        self.left_key = data[2]
        self.right_key = data[3]
        return data

    def normalise(self, x, y):
        '''
        Returns the normalised version of the vector (x,y) so that it
        becomes a unit vector.

        Args:
            x (float): the x component of the vector
            y (float): the y component of the vector

        Returns:
            [float, float]: the normalized version of the vector, where
                             it will be a unit vector.
        '''
        # Uses pythagoras to get the size of the vector
        magnitude = (x**2 + y**2)**0.5
        # Avoids division by zero error
        if (magnitude == 0):
            return [0, 0]
        return [x/magnitude, y/magnitude]

    def move_player(self, event):
        '''
        It takes in the keyboard inputs and sets the acceleration based on
        its corresponding button press.
        Called by the main input function in the MainGame class.
        '''
        # using acceleration makes the movement more smoother/fluid
        # movement keys
        if (event.char.lower() == self.up_key or
           event.keysym.lower() == self.up_key):
            self.acceleration[1] = -1
        if (event.char.lower() == self.left_key or
           event.keysym.lower() == self.left_key):
            self.acceleration[0] = -1
        if (event.char.lower() == self.down_key or
           event.keysym.lower() == self.down_key):
            self.acceleration[1] = 1
        if (event.char.lower() == self.right_key or
           event.keysym.lower() == self.right_key):
            self.acceleration[0] = 1

    def update(self):
        '''
        Changes the players world position, which is accessed by every other
        world entity and is used as an offset.
        Called every single frame provided that the game is not paused.
        '''
        self.velocity[0] += self.acceleration[0]
        self.velocity[1] += self.acceleration[1]

        # Normalised so the diagonals has constant magnitude
        self.velocity = self.normalise(self.velocity[0], self.velocity[1])
        self.velocity[0] *= self.MAX_PLAYER_VELOCITY
        self.velocity[1] *= self.MAX_PLAYER_VELOCITY

        # updates the players world position
        self.coordinates[0] += self.velocity[0]
        self.coordinates[1] += self.velocity[1]

    def __init__(self, window, canvas):
        '''
        Constructor for the player object

        Args:
            window (object): The main tkinter window
            canvas (object): The main tkinter canvas that the player will
                             be drawn to
        '''
        self.window = window
        self.canvas = canvas
        self.health = 100
        self.is_invincible = False
        # Movement variables
        self.velocity = [0, 0]
        self.coordinates = [0, 0]
        self.get_bindings()
        # creates a player rectangle at the center of the screen
        self.sprite = canvas.create_image(self.canvas.winfo_reqwidth()/2,
                                          self.canvas.winfo_reqheight()/2,
                                          image=self.window.player_img,
                                          anchor="center")
