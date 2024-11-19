from tkinter import Label


class Scoreboard:
    HEIGHT = 100

    def destroy(self):
        self.level_text.destroy()
        self.health_text.destroy()
        self.score_text.destroy()
        self.destroryed = True

    def update_values(self, canvas, player_health, score, level):
        '''
        Parameters:
            canvas : object
                the main canvas object where the scoreboard is displayed
            player_health : int
                the player's health at the current moment in the game
            score : int
                the players score at the current moment in the game
            level : int
                the level at the current moment in the game
        '''
        if (not self.destroyed):
            self.player_health = player_health
            self.score = score
            self.level = level
            # brings the UI to the top of the screen
            self.canvas.tag_raise(self.background)
            # changes the values of the labels to the updated values
            self.level_text.config(text=f"Level: {self.level}")
            self.health_text.config(text=f"Health: {self.player_health}")
            self.score_text.config(text=f"Score: {self.score}")

    def __init__(self, canvas, player_health, score, level):
        '''
        The scoreboard is the menu at the bottom of the screen in game

        Parameters:
            canvas : object
                the main canvas object where the scoreboard is displayed
            player_health : int
                the player's health at the current moment in the game
            score : int
                the players score at the current moment in the game
            level : int
                the level at the current moment in the game
        '''
        self.destroyed = False
        self.game_state = "begin"
        self.canvas = canvas
        self.player_health = player_health
        self.score = score
        self.level = level
        self.WINDOW_WIDTH = self.canvas.winfo_reqwidth()
        self.WINDOW_HEIGHT = self.canvas.winfo_reqheight()
        self.background = canvas.create_rectangle(0,
                                                  self.WINDOW_HEIGHT - self.HEIGHT,
                                                  self.WINDOW_WIDTH,
                                                  self.WINDOW_HEIGHT,
                                                  fill="#202020")
        # LEVEL TEXT DISPLAY
        self.level_text = Label(canvas, text=f"Level: {level}")
        self.level_text.place(x=10, y=self.WINDOW_HEIGHT - self.HEIGHT + 50)
        # HEALTH TEXT DISPLAY
        self.health_text = Label(canvas, text=f"Health: {player_health}")
        self.health_text.place(x=100, y=self.WINDOW_HEIGHT - self.HEIGHT + 50)
        # SCORE TEXT DISPLAY
        self.score_text = Label(canvas, text=f"Score: {score}")
        self.score_text.place(x=190, y=self.WINDOW_HEIGHT - self.HEIGHT + 50)
