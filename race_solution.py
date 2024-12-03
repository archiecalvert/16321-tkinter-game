"""
This is a stub for the COMP16321 Coding Challenge.
Do not edit or delete any lines given in this file that are marked with a "(s)".
(you can move them to different lines as long as you do not change the overall structure)

Place your code below the comments marked "#Your code here".

Each method is documented to explain what work is to be placed within it.

NOTE: You can create as many more methods as you need. However, you need to add 
self as a parameter of the new method and to call it with the prefix self.name 

EXAMPLE:

def individual_race_result(self, results_string, drivers_string, race_number):#(s)
    results_string = "1, 2, 3, 4, 5"
    single_digit = self.remove_highest_value(results_string)
    return(single_digit)

def remove_highest_value(self, results_string):
    results_string.pop(10)
    return results_string
"""


class Races:#(s)

    def read_results(self):#(s)
        """
            Task 1:
            Read the contents of the text file results.txt and return it as a single string.

            Returns: 
                str: The content of the text file as a single string
        """
        # Your code here
        file = open("results.txt", "r")
        results_string = ""
        for line in file.readlines():
            results_string += line
        file.close()
        return results_string
        pass

    def read_drivers(self):#(s)
        """
            Task 2:
            Read the contents of the text file drivers.txt and return it as a single string.

            Returns: 
                str: The content of the text file as a single string
        """
        # Your code here
        file = open("drivers.txt", "r")
        results_string = ""
        for line in file.readlines():
            results_string += line
        file.close()
        return results_string
        pass

    def individual_race_result(self, results_string, drivers_string, race_number):#(s)
        """
            Task 3:
            Calculate and Output the results of a specified race. Where the race to be outputted is given by the automarker.
            This method determines the results of a specific race which is denoted by the "race_number" parameter. The winner is the driver with the lowest overall time for completing the race.
            If a driver crashes or retires their position will be determined by which lap this happens on.
        
            Parameters:
                results_string (str): The text string from Task 1
                drivers_string (str): The text string from Task 2
                race_number (int): An integer denoting which race's results to be calculated

            Returns:
                str: The results from the specified race.
        """
        # Your code here
        def ordinal_suffix(num):
            if num >= 10 and (str(num)[len(str(num)) - 2:] == "11" or 
                              str(num)[len(str(num)) - 2:] == "12" or 
                              str(num)[len(str(num)) - 2:] == "13"):
                return "th"
            elif str(num)[len(str(num)) - 1] == "1":
                return "st"
            elif str(num)[len(str(num)) - 1] == "2":
                return "nd"
            elif str(num)[len(str(num)) - 1] == "3":
                return "rd"
            else:
                return "th"
                
        results_lines = results_string.split('\n')
        drivers_lines = drivers_string.split('\n')
        points = [25, 18, 15, 12, 10, 8, 6, 4, 2, 1, 0]
        results = []
        drivers_array = []
        data_dictionary = [{}]
        for driver in drivers_lines:
            drivers_array.append(driver.split(","))


        for line in results_lines:
            start_adding = False
            times_str = ""
            for i in range(0, len(line)):
                if line[i] == "[":
                    start_adding = True
                if(line[i] == "]"):
                        start_adding = False
                if start_adding:
                    times_str += line[i]     
            times_array = times_str.replace(" ", "").strip("[").split(",")
            curr_driver_no = (line.split(",")[1].replace(" ", ""))
            curr_race_no = int(line.split(",")[0].replace(" ", ""))

            if(curr_race_no == race_number):
                is_valid = True
                for time in times_array:
                    if(time == "crashed" or time == "retired"):
                        is_valid = False
                if is_valid:
                    sum = 0
                    for time in times_array:
                        sum += float(time)
                    results.append([curr_driver_no, sum, 0])
                else:
                    results.append([curr_driver_no, -1, 0])                


        '''if(len(results) > 0):
            return_str = f"Results from Race {race_number}:"
            sorted_array = sorted(results, key=lambda x:x[1])
            place = 0
            for item in sorted_array:
                if item[1] == -1:   #checks the sum time to see if its invalid
                    item[2] = 0
                else:
                    if (place != len(points)):
                        item[2] = points[place]
                        place += 1

            for i in range(len(sorted_array)):
                for driver in drivers_array:
                    if driver[0] == sorted_array[i][0]:
                        sorted_array[i][0] = driver[1]
            
            print(sorted_array)
            return return_str
            
        
            
        else:
            return "No Results Available for Race " + str(race_number)'''
        
        pass

    def driver_in_race_result(self, results_string, drivers_string, race_number, driver_number):#(s)
        """
            Task 4:
            Output the results of a specified driver for a specified race. Where the driver and race to be outputted is given by the automarker.
            This method determines the results for a certain drivers in a specific race where the driver is denoted by "driver_number" and race by the "race_number"
        
            Parameters:
                results_string (str): The text string from Task 1
                drivers_string (str): The text string from Task 2
                race_number (int): An integer denoting which race's results to use
                driver_number (int): An integer denoting which drivers details to use

            Returns:
                str: The specific drivers race result.
        """

        # Your code here

        pass

    def average_lap_times(self, results_string, drivers_string, race_number, driver_number):#(s)
        """
            Task 5:
            Output the average lap time for a specified driver to 2dp in a given race where both the driver number and race number is provided.
            The race number will be from 0-x where x is the final race in the input file. For example if race number = 2 then you provide the average lap time for the second race.
            If the race number provide is 0 then you should calculate their average lap time across every race.
        
            Parameters:
                results_string (str): The text string from Task 1
                drivers_string (str): The text string from Task 2
                race_number (int): The race number for the lap times to be averaged
                driver_number (int): The driver to be considered in the calculation

            Returns:
                float: The average lap times for the specified driver
                str: The relevant message if average lap time not appropriate
        """

        # Your code here

        pass

    def overall_table(self, results_string, drivers_string):#(s)
        """
            Task 5:
            Output the overall results table for all races.
            This is calculated by adding the points scored for each driver and placing them in order with the largest points total coming first.
        
            Parameters:
                results_string (str): The text string from Task 1
                drivers_string (str): The text string from Task 2

            Returns:
                str: The overall results table.
        """
        # Your code here

        pass

if __name__ == '__main__':
    # You can place any ad-hoc testing here
    my_instance = Races()
    task_1 = my_instance.read_results()
    # print(task_1)

    task_2 = my_instance.read_drivers()
    # print(task_2)

    task_3 = my_instance.individual_race_result(task_1, task_2, 1)
    print(task_3)

    pass