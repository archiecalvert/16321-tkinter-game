class Enemy:
    def __init__(self, window, canvas, health, x, speed):
        self.canvas = canvas
        self.window = window
        self.x = x
        self. health = health
        self.speed = speed
        self.sprite = canvas.draw_rectangle(0,0,0,0)
    
    def move_self(self):
        pass