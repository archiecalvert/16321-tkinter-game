grid = [[0,0,0,2], [0,1,0,0], [0,0,3,0], [4,0,0,0]]

#the total number of areas in the grid
area_count = len(grid)
#the width/height of the grid
length = int(len(grid)**0.5)
completed = False
while not completed:
	#Iterates through for each  numer 1-4
	for target in range(1, area_count + 1):
		row = 0
		#Stops before it goes over the edge of the grid
		while (row < area_count):
			col = 0
			#Stops before it goes over the edge of the grid
			while (col < area_count):
				target_in_area = False
				#Iterates through each item inside of the area to see if its already in the current area
				for y in range(row, row + length):
					for x in range(col, col + length):
						if (grid[y][x] == target):
							target_in_area = True
							break
				if not target_in_area:
					#list that contains the possible locations that the target could be in
					possibilities = []
					for y in range(row, row + length):
						for x in range(col, col + length):
							if (grid[y][x] == 0):
								current_row = grid[y]
								current_col = [item[x] for item in grid]
								if target not in current_row and target not in current_col:
									possibilities.append([y, x])
					#if the item is only able to be in one possible place
					if (len(possibilities) == 1):
						grid[possibilities[0][0]][possibilities[0][1]] = target
				col += length
			row += length
	#set to true so that if a zero isnt found, then its condition wont be modified by the loop below
	completed = True
	#checks to see if any more empty places are in the grid
	for area in grid:
		for item in area:
			if int(item) == 0:
				completed = False


#prints the completed grid
for area in grid:
	print(area)
