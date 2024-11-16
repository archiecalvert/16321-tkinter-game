import os
import sys
class Leaderboard:    
    def load_leaderboard_data(self):
        '''Loads leaderboard data from "leaderboard.txt" and adds it to an array.'''
        data = []
        leaderboard_file = open("data/leaderboard.txt", "r")
        for line in leaderboard_file:
            data.append(line.split(","))
        leaderboard_file.close()
        return data
    def sort_data(self, data):
        for entry in data:
            pass
            
    def __init__(self, window, canvas):
        self.canvas = canvas
        self.window = window
        self.WINDOW_WIDTH = self.canvas.winfo_reqwidth()
        self.WINDOW_HEIGHT = self.canvas.winfo_reqheight()
        self.title = canvas.create_image(self.WINDOW_WIDTH/2, 100,
                                         image = self.window.leaderboard_title,
                                          anchor = "center")
        
        
        