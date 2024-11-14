class Bullet:
    BULLET_WIDTH = 5
    BULLET_HEIGHT = 5
    direction = [0,0]
    position = [0,0]
    def normalise(self, x, y):
        magnitude = (x**2 + y**2)**0.5
        #Avoids division by zero error
        if(magnitude == 0): return [0,0]
        return [x/magnitude, y/magnitude]
    def get_width(self):
        return self.BULLET_WIDTH
    def get_height(self):
        return self.BULLET_HEIGHT
    def __init__(self, window, canvas, origin, target):
        self.canvas = canvas
        self.window = window
        self.WINDOW_HEIGHT = window.winfo_reqheight()
        self.WINDOW_WIDTH = window.winfo_reqwidth()
        
        #calculates the relative components of the direction vector
        self.direction[0] = self.WINDOW_WIDTH/2 - target[0]
        self.direction[1] = self.WINDOW_HEIGHT/2 - target[1]
        #normalises the vector so that the magnitude can be constant
        self.direction = self.normalise(self.direction[0], self.direction[1])
        
        #Places the bullet in the middle of the screen initially when created
        self.position = origin
        self.sprite = self.canvas.create_rectangle(self.position[0], self.position[1], self.position[0] + self.BULLET_WIDTH, self.position[0] + self.BULLET_HEIGHT, fill="yellow")        
        pass
    def get_sprite_reference(self):
        return self.sprite
    def get_direction(self):
        return self.direction
    def update(self, player_coordinates):
        self.position[0] -= self.direction[0]*10
        self.position[1] -= self.direction[1]*10
        self.canvas.coords(self.sprite, self.position[0], self.position[1], self.position[0] + self.BULLET_WIDTH, self.position[1] + self.BULLET_HEIGHT)
        pass
    
        