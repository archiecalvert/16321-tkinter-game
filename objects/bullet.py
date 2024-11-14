class Bullet:
    BULLET_WIDTH = 5
    BULLET_HEIGHT = 5
    
    direction = [0,0]
    def normalise(self, x, y):
        magnitude = (x**2 + y**2)**0.5
        if(magnitude == 0): return [0,0]
        return [x/magnitude, y/magnitude]
    def __init__(self, window, canvas, target_x, target_y):
        self.canvas = canvas
        self.window = window
        self.WINDOW_HEIGHT = window.winfo_reqheight()
        self.WINDOW_WIDTH = window.winfo_reqwidth()
        
        self.direction[0] = self.WINDOW_WIDTH/2 - target_x
        self.direction[1] = self.WINDOW_HEIGHT/2 - target_y
        self.direction = self.normalise(self.direction[0], self.direction[1])
        
        self.sprite = self.canvas.create_rectangle(self.WINDOW_WIDTH/2, self.WINDOW_HEIGHT/2, self.WINDOW_WIDTH/2 + self.BULLET_WIDTH, self.WINDOW_HEIGHT/2 + self.BULLET_HEIGHT, fill="yellow")        
        pass
    def update(self):
        self.canvas.move(self.sprite, -(self.direction[0]*10), -self.direction[1]*10)
        pass
    def get_sprite_reference(self):
        return self.sprite
    def get_direction(self):
        return self.direction
        