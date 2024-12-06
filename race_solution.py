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
        drivers = []
        race_data = []
        current_race_data = []
        points = [25, 18, 15, 12, 10, 8, 6, 4, 2, 1, 0]
        return_string = ""
        def ordinal_suffix(num):
            '''
            Returns the ordinal suffix for a number
                e.g. 1 -> st
            '''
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
        
        '''Parses the driver data'''
        lines = drivers_string.split('\n')
        for line in lines:
            drivers.append(line.split(','))
            end = len(drivers) - 1
            # Line below removes the whitespace at the beginning of the line
            drivers[end] = [drivers[end][0].strip(), drivers[end][1].strip(), drivers[end][2].strip()]

        '''
        Parses the driver data
        race_data = [RACE NO, DRIVER NO, DRIVER NAME, SUM TOTAL, FINISHED?, *RACE DATA]
        '''
        lines = results_string.split('\n')
        # iterates through each entry
        for line in lines:
            # seperates the entry for a driver
            current_entry = line.split(",")
            data = []
            for element in current_entry:
                data.append(element.strip().replace("[", "").replace("]", ""))
            
            # Gets the sum of the lap times
            sum = 0
            status = "Finished"
            for i in range(2, len(data)):
                if(data[i] == "retired" or data[i] == "crashed"):
                    status = f"{data[i]}:{i - 1}"
                else:
                    sum += float(data[i])
            driver_name = ""
            # Gets the drivers name
            for driver in drivers:
                if driver[0] == data[1]:
                    driver_name = driver[1]
            race_data.append([data[0], data[1], driver_name, sum, status])
            temp = race_data[len(race_data) - 1]
            # Adds in the individual lap times to the data
            for i in range(2, len(data)):
                temp.append(data[i])
            race_data[len(race_data) - 1] = temp
            
        
        '''
        Extracts the race data for the current race
        '''
        for entry in race_data:
            # entry[0] = corresponding race number for the race
            if int(entry[0]) == race_number:
                current_race_data.append(entry)
                
        
        '''
        Sorts the race data based on the sum total
        Also adds the number of points achieved into the last index
        '''
        data_finished = []
        data_dnf = []
        for i in range(len(current_race_data)):
            # checks to see if the current racer finished the race
            if not("retired" in current_race_data[i][4] or "crashed" in current_race_data[i][4]):
                data_finished.append(current_race_data[i])
            else:
                data_dnf.append(current_race_data[i])
        # sorts the data of the racers who finished all laps
        finished_sorted_array = sorted(data_finished, key=lambda x:x[3])
        
        # sorts the data of the racers who didnt finish all laps
        data_dnf = sorted(data_dnf, key=lambda x:x[4].split(":")[1], reverse=True)
        dnf_dict = {}
        # adds the crashes/retires to a dictionary where the key is the lap in question
        for item in data_dnf:
            # checks to see if a key for the lap exists
            if dnf_dict.get(item[4].split(":")[1]) == None:
                dnf_dict[item[4].split(":")[1]] = [item]
            else:
                # if it does, it will add to the list
                temp = dnf_dict.get(item[4].split(":")[1])
                temp.append(item)
                dnf_dict[item[4].split(":")[1]] = temp
        
        for key in dnf_dict:
            if(key == "1"):
                # will sort the entries alphabetically
                dnf_dict["1"] = sorted(dnf_dict["1"], key=lambda x:x[2].lower())
            else:
                # sorts the entries numerically on the sum of their laptime
                dnf_dict[key] = sorted(dnf_dict[key], key=lambda x:x[3])
                
        
        position = 0
        for i in range(len(finished_sorted_array)):
            if(points[position] != 0):
                finished_sorted_array[i].append(points[position])
                position += 1
            else:
                finished_sorted_array[i].append(0)
        final_position = 1
        if len(current_race_data) == 0:
            return_string = "No Results Available for Race " + str(race_number)
            return return_string
        else:
            return_string = f"Results from Race {race_number}: "
            for item in finished_sorted_array:
                return_string += f"{str(final_position) + ordinal_suffix(final_position)} {item[2]} {item[len(item) - 1]}pts, "
                final_position += 1
            for key in dnf_dict:
                for item in dnf_dict[key]:
                    return_string += f"{str(final_position) + ordinal_suffix(final_position)} {item[2]} 0pts, "
                    final_position += 1
            return_string = return_string[:len(return_string) - 2]
            return return_string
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
        drivers = []
        race_data = []
        current_race_data = []
        '''Parses the driver data'''
        lines = drivers_string.split('\n')
        for line in lines:
            drivers.append(line.split(','))
            end = len(drivers) - 1
            # Line below removes the whitespace at the beginning of the line
            drivers[end] = [drivers[end][0].strip(), drivers[end][1].strip(), drivers[end][2].strip()]

        '''
        Parses the driver data
        race_data = [RACE NO, DRIVER NO, DRIVER NAME, SUM TOTAL, FINISHED?, *RACE DATA]
        '''
        lines = results_string.split('\n')
        # iterates through each entry
        for line in lines:
            # seperates the entry for a driver
            current_entry = line.split(",")
            data = []
            for element in current_entry:
                data.append(element.strip().replace("[", "").replace("]", ""))
            
            # Gets the sum of the lap times
            sum = 0
            status = "Finished"
            for i in range(2, len(data)):
                if(data[i] == "retired" or data[i] == "crashed"):
                    status = f"{data[i]}:{i - 1}"
                else:
                    sum += float(data[i])
            driver_name = ""
            # Gets the drivers name
            for driver in drivers:
                if driver[0] == data[1]:
                    driver_name = driver[1]
            race_data.append([data[0], data[1], driver_name, sum, status])
            temp = race_data[len(race_data) - 1]
            # Adds in the individual lap times to the data
            for i in range(2, len(data)):
                temp.append(data[i])
            race_data[len(race_data) - 1] = temp
            
        '''
        Extracts the race data for the current race
        '''
        for entry in race_data:
            # entry[0] = corresponding race number for the race
            if int(entry[0]) == race_number:
                current_race_data.append(entry)
        
        # checks if there is any data for the given race
        if len(current_race_data) == 0:
            return "No Results Available for Race " + str(race_number)
        else:
            driver_data = None
            for item in current_race_data:
                # extracts the relevant data for the given driver
                if item[1] == str(driver_number):
                    driver_data = item
            if driver_data is None:
                return f"No Results Available for Driver {str(driver_number)}, Race {str(race_number)}"
            
            # gets the team that the driver belongs to
            team = ""
            for driver in drivers:
                if str(driver[0]) == str(driver_number):
                    team = driver[2]
            
            # gets the status of the driver (e.g retired, crashed, or neither)
            status = ""
            if driver_data[len(driver_data) - 1] == "retired":
                status = "Retired"
            elif driver_data[len(driver_data) - 1] == "crashed":
                status = "Crashed"

            if status != "":
                return f"Results for Driver {str(driver_number)}, Race {str(race_number)}: {driver_data[2]}, {team}, {status}"
            else:
                # if the driver completes all laps
                minutes = int(driver_data[3] // 60)
                seconds = round(driver_data[3] - (minutes * 60))
                return f"Results for Driver {str(driver_number)}, Race {str(race_number)}: {driver_data[2]}, {team}, {minutes}mins {seconds}secs"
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
        drivers = []
        race_data = []
        current_race_data = []
        '''Parses the driver data'''
        lines = drivers_string.split('\n')
        for line in lines:
            drivers.append(line.split(','))
            end = len(drivers) - 1
            # Line below removes the whitespace at the beginning of the line
            drivers[end] = [drivers[end][0].strip(), drivers[end][1].strip(), drivers[end][2].strip()]

        '''
        Parses the driver data
        race_data = [RACE NO, DRIVER NO, DRIVER NAME, SUM TOTAL, FINISHED?, *RACE DATA]
        '''
        lines = results_string.split('\n')
        # iterates through each entry
        for line in lines:
            # seperates the entry for a driver
            current_entry = line.split(",")
            data = []
            for element in current_entry:
                data.append(element.strip().replace("[", "").replace("]", ""))
            
            # Gets the sum of the lap times
            sum = 0
            status = "Finished"
            for i in range(2, len(data)):
                if(data[i] == "retired" or data[i] == "crashed"):
                    status = f"{data[i]}:{i - 1}"
                else:
                    sum += float(data[i])
            driver_name = ""
            # Gets the drivers name
            for driver in drivers:
                if driver[0] == data[1]:
                    driver_name = driver[1]
            race_data.append([data[0], data[1], driver_name, sum, status])
            temp = race_data[len(race_data) - 1]
            # Adds in the individual lap times to the data
            for i in range(2, len(data)):
                temp.append(data[i])
            race_data[len(race_data) - 1] = temp

        # outputs the average lap time for all races
        if race_number == 0:
            sum = 0
            num_of_laps = 0
            for entry in race_data:
                if int(entry[1]) == driver_number:
                    if entry[4] == "Finished":
                        num_of_laps += len(entry) - 5
                    else:
                        # extra needed as the last lap of their race shouldn't be counted
                        num_of_laps += len(entry) - 6
                    sum += entry[3]
            
            average_lap_time = sum / num_of_laps
            return round(average_lap_time, 2)
        
        else:
            # when looking at a specific race
            for entry in race_data:
                if int(entry[0]) == race_number and int(entry[1]) == driver_number:
                    current_race_data = entry
            # will be zero if crashed or retired on the first lap (sum = 0)
            if current_race_data[3] == 0:
                return "No Average Lap Time Available"
            else:
                if current_race_data[4] == "Finished":
                    count = len(current_race_data) - 5
                else:
                    # extra needed as the last lap of their race shouldn't be counted
                    count = len(current_race_data) - 6
                average_lap_time = float(current_race_data[3] / count)
                return round(average_lap_time, 2)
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
        drivers = []
        race_data = []
        current_race_data = []
        points = [25, 18, 15, 12, 10, 8, 6, 4, 2, 1, 0]

        '''Parses the driver data'''
        lines = drivers_string.split('\n')
        for line in lines:
            drivers.append(line.split(','))
            end = len(drivers) - 1
            # Line below removes the whitespace at the beginning of the line
            drivers[end] = [drivers[end][0].strip(), drivers[end][1].strip(), drivers[end][2].strip()]

        '''
        Parses the driver data
        race_data = [RACE NO, DRIVER NO, DRIVER NAME, SUM TOTAL, FINISHED?, *RACE DATA]
        '''
        lines = results_string.split('\n')
        # iterates through each entry
        for line in lines:
            # seperates the entry for a driver
            current_entry = line.split(",")
            data = []
            for element in current_entry:
                data.append(element.strip().replace("[", "").replace("]", ""))
            
            # Gets the sum of the lap times
            sum = 0
            status = "Finished"
            for i in range(2, len(data)):
                if(data[i] == "retired" or data[i] == "crashed"):
                    status = f"{data[i]}:{i - 1}"
                else:
                    sum += float(data[i])
            driver_name = ""
            # Gets the drivers name
            for driver in drivers:
                if driver[0] == data[1]:
                    driver_name = driver[1]
            race_data.append([data[0], data[1], driver_name, sum, status])
            temp = race_data[len(race_data) - 1]
            # Adds in the individual lap times to the data
            for i in range(2, len(data)):
                temp.append(data[i])
            race_data[len(race_data) - 1] = temp
        race_dictionary = {}
        # Adds the race data 
        for entry in race_data:
            if race_dictionary.get(entry[0]) == None:
                race_dictionary[entry[0]] = [entry]
            else:
                temp = race_dictionary[entry[0]]
                temp.append(entry)
                race_dictionary[entry[0]] = temp

        # data = [points, *positions]
        results_of_all = []
        for race in race_dictionary:
            data = self.individual_race_result(results_string, drivers_string, int(race))
            separated = data.split(",")
            for i in separated:
                data2 = i.split(" ")
                extracted = (data2[len(data2) - 4:])
                extracted[0] = extracted[0].replace("st", "").replace("nd", "").replace("rd", "").replace("th", "")
                extracted[3] = extracted[3].replace("pts", "")
                results_of_all.append([int(extracted[0]), f"{extracted[1]} {extracted[2]}", int(extracted[3])])
        final_results = []
        for result in results_of_all:
            in_results = False
            for entry in final_results:
                if result[1] == entry[0]:
                    in_results = True
            if not in_results:
                final_results.append([result[1], result[2], result[0]])
            else:
                for i in range(len(final_results)):
                    if result[1] == final_results[i][0]:
                        final_results[i][1] += result[2]
                        final_results[i].append(result[0])
        final_results.sort(key=lambda x: x[1], reverse=True)
        
        # creates a dictionary where the position of the racer is recorded
        # key = DRIVER NAME
        # value = [*position data]
        freq_dict = {}
        for result in final_results:
            freq_dict[result[0]] = [0] * len(final_results)
            for element in result[2:]:
                if element in freq_dict[result[0]]:
                    freq_dict[result[0]][element - 1] = freq_dict[result[0]][element - 1] + 1
                else:
                    freq_dict[result[0]][element - 1] = 1

        # sorts the results in ascending position order
        for result in final_results:
            temp = result[2:]
            temp.sort(key=lambda x: x)
            result[2:] = temp
        # puts the points into a dictionary
        points_dict = {}
        for result in final_results:
            if points_dict.get(result[1]) == None:
                points_dict[result[1]] = [result]
            else:
                temp = points_dict[result[1]]
                temp.append(result)
                points_dict[result[1]] = temp
        for points in points_dict:
            # sorts based on points going through the list
            # if there is still conflict, it then sorts alphabetically
            points_dict[points].sort(key=lambda x: ([x[element + 2] for element in range(len(x) - 2)], x[0]))

        race_team_dict = {}
        lines = drivers_string.split('\n')
        
        def ordinal_suffix(num):
            '''
            Returns the ordinal suffix for a number
                e.g. 1 -> st
            '''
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
        
        for line in lines:
            data = line.split(",")
            data = [element.strip() for element in data]
            race_team_dict[data[1]] = data[2]
        result_str = "Overall Results: "
        position = 1
        for point in points_dict:
            for element in points_dict[point]:
                result_str += f"{str(position)}{ordinal_suffix(position)} {element[0]} {race_team_dict[element[0]]} {str(element[1])}pts, "
                position += 1             
        return result_str[:len(result_str) - 2]
        pass 
                
                
if __name__ == '__main__':
    import os
    os.system('cls')
    race_num = 0
    driver_num = 7
    # You can place any ad-hoc testing here
    my_instance = Races()
    task_1 = my_instance.read_results()
    print(task_1)

    task_2 = my_instance.read_drivers()
    print(task_2)

    task_3 = my_instance.individual_race_result(task_1, task_2, 1)
    print(task_3)
    task_3 = my_instance.individual_race_result(task_1, task_2, 2)
    print(task_3)

    task_4 = my_instance.driver_in_race_result(task_1, task_2, race_num, driver_num)
    print(task_4)
    
    task_5 = my_instance.average_lap_times(task_1, task_2, race_num, driver_num)
    print(task_5)
    
    task_6 = my_instance.overall_table(task_1, task_2)
    print(task_6)
    pass
    pass