import os
import sys
class Leaderboard:    
    def load_leaderboard_data(self):
        '''Loads leaderboard data from "leaderboard.txt" and adds it to an array.'''
        loaded_data = []
        leaderboard_file = open("data/leaderboard.txt", "r")
        for line in leaderboard_file:
            loaded_data.append(line.split(","))
        leaderboard_file.close()
        data = []
        for i in range(len(loaded_data)):
            data.append([loaded_data[i][0], int(loaded_data[i][1]), int(loaded_data[i][2].replace("\n", ""))])
        return data
    def sort_data(self, data):
        def second_item(value):
            return value[1]
        return data.sort(key=second_item)
            
    def __init__(self, window, canvas):
        self.canvas = canvas
        self.window = window
        self.WINDOW_WIDTH = self.canvas.winfo_reqwidth()
        self.WINDOW_HEIGHT = self.canvas.winfo_reqheight()
        self.title = canvas.create_image(self.WINDOW_WIDTH/2, 200,
                                         image = self.window.leaderboard_title,
                                          anchor = "center")
        data = self.load_leaderboard_data()
        print(data)
        
        
        
        