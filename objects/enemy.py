class Enemy:
    def move_self(self, player):
        #using acceleration makes the movement more smoother/fluid
        #movement keys
        if(player.coordinates[0]):
            self.acceleration[1] = -0.5
        if(event.char.lower() == "a"):
            self.acceleration[0] = -0.5
        if(event.char.lower() == "s"):
            self.acceleration[1] = 0.5
        if(event.char.lower() == "d"):
            self.acceleration[0] = 0.5
    
    
    
    def __init__(self, window, canvas, health, x, speed, origin):
        self.canvas = canvas
        self.window = window
        self.x = x
        self. health = health
        self.speed = speed
        self.sprite = canvas.draw_rectangle(0,0,0,0)
