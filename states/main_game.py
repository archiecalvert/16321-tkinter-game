from objects.player import Player
import random
class MainGame:
    FPS = 100
    STAR_COUNT = 50
    STAR_SPEED = 2
    enemies = []
    stars = []
    bullets = []
    def __init__(self, window, canvas):
        self.WINDOW_WIDTH = canvas.winfo_reqwidth()
        self.WINDOW_HEIGHT = canvas.winfo_reqheight()
        self.window = window
        self.canvas = canvas
        #Creates stars and distributes them randomly on screen
        for i in range(self.STAR_COUNT):
            x = random.randint(0, self.WINDOW_WIDTH)
            y = random.randint(0, self.WINDOW_HEIGHT)
            self.stars.append(self.canvas.create_rectangle(x, y, x+5, y+5, fill="white"))
        self.player = Player(self.window, self.canvas)
        self.game_loop()
    def update_stars(self):
        for star in self.stars:
            self.canvas.move(star, 0, self.STAR_SPEED)
            if self.canvas.coords(star)[1] > self.WINDOW_HEIGHT:
                self.canvas.move(star, 0, -self.WINDOW_HEIGHT)
    def update_bullets(self):
        for bullet in self.bullets:
            bullet.update()
    def game_loop(self):
        '''Responsible for updating all game objects in the game. It runs at a fixed framerate stated by the constant "FPS"'''
        self.player.update()
        self.update_stars()
        #Updates the game loop after 1/FPS seconds
        self.window.after(int(1000/self.FPS), self.game_loop)