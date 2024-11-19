from tkinter import Label


class Scoreboard:
    HEIGHT = 100

    def destroy(self):
        self.level_text.destroy()
        self.score_text.destroy()
        self.destroryed = True

    def update_values(self, canvas, player_health, score, level, mothership_health):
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
            self.canvas.tag_raise(self.player_health_bar_background)
            self.canvas.tag_raise(self.player_health_bar_foreground)
            self.canvas.tag_raise(self.mothership_health_bar_background)
            self.canvas.tag_raise(self.mothership_health_bar_foreground)
            # changes the values of the labels to the updated values
            self.level_text.config(text=f"Level\n{self.level}")
            self.score_text.config(text=f"Score\n{self.score}")
            # adjusts the width of the health bar foreground
            width = int(340*(player_health/100))
            if width < 0:
                width = 0
            self.canvas.coords(self.player_health_bar_foreground,
                               55,
                               self.WINDOW_HEIGHT - self.HEIGHT + 37,
                               55 + width,
                               self.WINDOW_HEIGHT - self.HEIGHT + 55)
            self.canvas.coords(self.mothership_health_bar_foreground,
                               self.WINDOW_WIDTH - 55 - int(330*(mothership_health/self.max_mothership_health)),
                               self.WINDOW_HEIGHT - self.HEIGHT + 37,
                               self.WINDOW_WIDTH - 55,
                               self.WINDOW_HEIGHT - self.HEIGHT + 55,)

    def __init__(self, canvas, player_health, score, level, max_mothership_health):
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
        self.max_mothership_health = max_mothership_health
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
        self.level_text = Label(canvas,
                                text=f"Level\n{level}",
                                font=(("Arial", 20, "bold")),
                                fg="white",
                                bg="#202020",
                                width=5)
        self.level_text.place(x=self.WINDOW_WIDTH/2 - 150, y=self.WINDOW_HEIGHT - self.HEIGHT + 15)
        # SCORE TEXT DISPLAY
        self.score_text = Label(canvas,
                                text=f"Score\n{score}",
                                font=(("Arial", 20, "bold")),
                                fg="white",
                                bg="#202020")
        self.score_text.place(x=self.WINDOW_WIDTH/2 + 100, y=self.WINDOW_HEIGHT - self.HEIGHT + 15)
        # HEALTH BAR DISPLAY
        self.player_health_bar_background = self.canvas.create_rectangle(50,
                                     self.WINDOW_HEIGHT - self.HEIGHT + 30,
                                     400,
                                     self.WINDOW_HEIGHT - self.HEIGHT + 60,
                                     fill="black")
        self.player_health_bar_foreground = self.canvas.create_rectangle(55,
                                     self.WINDOW_HEIGHT - self.HEIGHT + 37,
                                     55 + int(340*(player_health/100)),
                                     self.WINDOW_HEIGHT - self.HEIGHT + 55,
                                     fill="red")
        self.mothership_health_bar_background = self.canvas.create_rectangle(self.WINDOW_WIDTH - 50 - 340,
                                     self.WINDOW_HEIGHT - self.HEIGHT + 30,
                                     self.WINDOW_WIDTH - 50,
                                     self.WINDOW_HEIGHT - self.HEIGHT + 60,
                                     fill="black")
        self.mothership_health_bar_foreground = self.canvas.create_rectangle(self.WINDOW_WIDTH - 55 - int(340*(max_mothership_health/max_mothership_health)),
                                     self.WINDOW_HEIGHT - self.HEIGHT + 37,
                                     self.WINDOW_WIDTH - 55,
                                     self.WINDOW_HEIGHT - self.HEIGHT + 55,
                                     fill="purple")
