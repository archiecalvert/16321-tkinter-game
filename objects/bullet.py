class Bullet:
    BULLET_WIDTH = 5
    BULLET_HEIGHT = 10
    def __init__(self, window, canvas, velocityX, velocityY, originX, originY):
        self.velocityX = velocityX
        self.velocityY = velocityY
        self.canvas = canvas
        self.window = window
        self.sprite = self.canvas.create_rectangle(originX, originY, originX + self.BULLET_WIDTH, originY + self.BULLET_HEIGHT, fill="yellow")
        
        pass
    def update(self):
        self.canvas.move(self.sprite, self.velocityX, self.velocityY)
        