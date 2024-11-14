class Mothership():
    SHIP_WIDTH = 300
    SHIP_HEIGHT = 100
    health = 100
    def get_health(self):
        return self.health
    def damage(self, amount):
        self.health -= amount
        pass
    def get_width(self):
        return self.SHIP_WIDTH
    def get_height(self):
        return self.SHIP_HEIGHT
    def get_sprite_reference(self):
        return self.sprite
    def update(self, player_coordinates):
        '''Moves the ship relative to the player coordinates'''
        self.canvas.coords(self.sprite, self.coordinates[0] - player_coordinates[0], -player_coordinates[1] + self.coordinates[1], -player_coordinates[0] + self.SHIP_WIDTH + self.coordinates[0], -player_coordinates[1] + self.SHIP_HEIGHT + self.coordinates[1])
    def __init__(self, window, canvas):
        self.window = window
        self.canvas = canvas
        #Places the ship in the middle of the screen horizontally, and at the top of the screen
        self.coordinates = [(self.window.winfo_reqwidth() - self.SHIP_WIDTH)/2, 0]
        self.health = 100
        self.sprite = self.canvas.create_rectangle((self.canvas.winfo_reqwidth() - self.SHIP_WIDTH)/2, 400 - self.SHIP_HEIGHT/2, (self.canvas.winfo_reqwidth() + self.SHIP_WIDTH)/2, 400 + self.SHIP_HEIGHT/2, fill="purple")        