class Player:
    player_health = 100
    def __init__(self, window, canvas):
        self.window = window
        self.canvas = canvas
        self.sprite = canvas.create_rectangle(120,120, 50,50)
        canvas.pack()
        pass
    def move_player(self, event, directi):
        pass