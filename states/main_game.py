from objects.player import Player
class MainGame:
    FPS = 100
    is_running = False
    enemies = []
    def __init__(self, window, canvas):
        self.window = window
        self.canvas = canvas
        self.is_running = True
        self.player = Player(self.window, self.canvas)
        self.window = window
        self.game_loop()

    def game_loop(self):
        '''Responsible for updating all game objects in the game. It runs at a fixed framerate stated by the constant "FPS"'''
        print(str(1000/self.FPS))
        self.window.after(int(1000/self.FPS), self.game_loop)