'''
File name: scoreboard.py
Author: Archie Calvert
Date: 2024-11-20
Description:
    This file is an object for the scoreboard at the bottom of the
    screen whilst in game.
    It displays the player health bar on the left, mothership health
    bar on the right, and game data in the middle
'''
from tkinter import Label


class Scoreboard:
    '''
    When instantiated, the scoreboard will appear at the bottom of the screen
    above all other assets (except the boss key overlay), and will update
    itself every frame
    '''
    HEIGHT = 100

    def destroy(self):
        '''This will completely remove the scoreboard from the screen'''
        self.level_text.destroy()
        self.score_text.destroy()
        self.lives_text.destroy()
        self.destroryed = True

    def hide_graphics(self):
        '''
        Used to hide the text elements on screen when the boss key
        is activated
        '''
        self.level_text.destroy()
        self.score_text.destroy()
        self.lives_text.destroy()

    def show_graphics(self):
        '''
        Used to show the text elements on screen when the boss
        key is deactivated
        '''
        # LEVEL TEXT DISPLAY
        self.level_text = Label(self.canvas,
                                text=f"Level\n{self.level}",
                                font=(("Arial", 20, "bold")),
                                fg="white",
                                bg="#202020",
                                width=5)
        self.level_text.place(x=self.WINDOW_WIDTH/2 - 190,
                              y=self.WINDOW_HEIGHT - self.HEIGHT + 15)
        # SCORE TEXT DISPLAY
        self.score_text = Label(self.canvas,
                                text=f"Score\n{self.score}",
                                font=(("Arial", 20, "bold")),
                                fg="white",
                                bg="#202020")
        self.score_text.place(x=self.WINDOW_WIDTH/2 - 40,
                              y=self.WINDOW_HEIGHT - self.HEIGHT + 15)
        # LIVES TEXT DISPLAY
        self.lives_text = Label(self.canvas,
                                text=f"Lives\n{self.lives}",
                                font=(("Arial", 20, "bold")),
                                fg="white",
                                bg="#202020")
        self.lives_text.place(x=self.WINDOW_WIDTH/2 + 110,
                              y=self.WINDOW_HEIGHT - self.HEIGHT + 15)

    def update_values(
        self, canvas, player_health, score, level,
            mothership_health, lives):
        '''
        Updates the different elements of scoreboard every game frame

        Args:
            canvas (object): the main canvas object where the scoreboard
                             is displayed
            player_health (int): the player's health at the current moment
                             in the game
            score (int): the players score at the current moment in the game
            level (int): the level at the current moment in the game
            mothership_health (int): the currrent health of the mothership
            lives (int): the number of lives the player has left at the
                         current moment
        '''
        if not self.destroyed:
            self.player_health = player_health
            self.score = score
            self.level = level
            self.lives = lives
            # brings the UI to the top of the screen
            self.canvas.tag_raise(self.background)
            self.canvas.tag_raise(self.player_health_bar_background)
            self.canvas.tag_raise(self.player_health_bar_foreground)
            self.canvas.tag_raise(self.mothership_health_bar_background)
            self.canvas.tag_raise(self.mothership_health_bar_foreground)
            self.canvas.tag_raise(self.player_heart_icon)
            self.canvas.tag_raise(self.mothership_heart_icon)
            # changes the values of the labels to the updated values
            self.level_text.config(text=f"Level\n{self.level}")
            self.score_text.config(text=f"Score\n{self.score}")
            self.lives_text.config(text=f"Lives\n{self.lives}")
            # adjusts the width of the health bar foreground
            width = int(340*(player_health/100))
            if width < 0:
                width = 0
            # the width of the mothership healthbar
            bar_width = self.WINDOW_WIDTH - 55 - int(
                330*(mothership_health/self.max_mothership_health))
            self.canvas.coords(self.player_health_bar_foreground,
                               55,
                               self.WINDOW_HEIGHT - self.HEIGHT + 37,
                               55 + width,
                               self.WINDOW_HEIGHT - self.HEIGHT + 55)
            self.canvas.coords(self.mothership_health_bar_foreground,
                               bar_width,
                               self.WINDOW_HEIGHT - self.HEIGHT + 37,
                               self.WINDOW_WIDTH - 55,
                               self.WINDOW_HEIGHT - self.HEIGHT + 55,)

    def __init__(
        self, canvas, player_health, score, level,
            max_mothership_health, lives):
        '''
        The scoreboard is the menu at the bottom of the screen in game

        Args:
            canvas (object): the main canvas object where the scoreboard
                             is displayed
            player_health (int): the player's health at the current moment
                                 in the game
            score (int): the players score at the current moment in the game
            level (int): the level at the current moment in the game
            max_mothership_health (int): the maximum mothership health
                                         (the health it spawns with)
            lives (int): the number of lives the player currently has
        '''
        self.max_mothership_health = max_mothership_health
        self.destroyed = False
        self.game_state = "begin"
        self.canvas = canvas
        self.player_health = player_health
        self.score = score
        self.level = level
        self.lives = lives
        self.WINDOW_WIDTH = self.canvas.winfo_reqwidth()
        self.WINDOW_HEIGHT = self.canvas.winfo_reqheight()
        self.background = canvas.create_rectangle(
            0,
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
        self.level_text.place(x=self.WINDOW_WIDTH/2 - 190,
                              y=self.WINDOW_HEIGHT - self.HEIGHT + 15)
        # SCORE TEXT DISPLAY
        self.score_text = Label(canvas,
                                text=f"Score\n{score}",
                                font=(("Arial", 20, "bold")),
                                fg="white",
                                bg="#202020")
        self.score_text.place(x=self.WINDOW_WIDTH/2 - 40,
                              y=self.WINDOW_HEIGHT - self.HEIGHT + 15)
        # LIVES TEXT DISPLAY
        self.lives_text = Label(canvas,
                                text=f"Lives\n{lives}",
                                font=(("Arial", 20, "bold")),
                                fg="white",
                                bg="#202020")
        self.lives_text.place(x=self.WINDOW_WIDTH/2 + 110,
                              y=self.WINDOW_HEIGHT - self.HEIGHT + 15)
        # HEALTH BAR DISPLAY
        self.player_health_bar_background = self.canvas.create_rectangle(
            50,
            self.WINDOW_HEIGHT - self.HEIGHT + 30,
            400,
            self.WINDOW_HEIGHT - self.HEIGHT + 60,
            fill="black")
        self.player_health_bar_foreground = self.canvas.create_rectangle(
            55,
            self.WINDOW_HEIGHT - self.HEIGHT + 37,
            55 + int(340*(player_health/100)),
            self.WINDOW_HEIGHT - self.HEIGHT + 55,
            fill="red")
        self.mothership_health_bar_background = self.canvas.create_rectangle(
            self.WINDOW_WIDTH - 390,
            self.WINDOW_HEIGHT - self.HEIGHT + 30,
            self.WINDOW_WIDTH - 50,
            self.WINDOW_HEIGHT - self.HEIGHT + 60,
            fill="black")
        bar_width = self.WINDOW_WIDTH - 55 - int(
            340*(max_mothership_health/max_mothership_health))
        self.mothership_health_bar_foreground = self.canvas.create_rectangle(
            bar_width,
            self.WINDOW_HEIGHT - self.HEIGHT + 37,
            self.WINDOW_WIDTH - 55,
            self.WINDOW_HEIGHT - self.HEIGHT + 55,
            fill="#7700FF")
        self.player_heart_icon = self.canvas.create_image(
            458,
            self.WINDOW_HEIGHT - self.HEIGHT + 48,
            image=self.canvas.heart_icon_player_img,
            anchor="center")
        self.mothership_heart_icon = self.canvas.create_image(
            self.WINDOW_WIDTH - 442,
            self.WINDOW_HEIGHT - self.HEIGHT + 48,
            image=self.canvas.heart_icon_enemy_img,
            anchor="center")
