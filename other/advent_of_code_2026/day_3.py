input_array = []

# Load in data
with open("input.txt") as f:
    for line in f:
        sub_array = []
        for character in line:
            sub_array.append(character)
        input_array.append(sub_array)

input_columns = len(input_array[0]) - 1
input_rows = len(input_array)

print("Input Columns: " + str(len(input_array[0]) - 1))
print("Input Rows: " + str(len(input_array)))
print("------------------------------")

# Plan: check every possible square at every possible coordinate where that coordinate would be the top left of a square
# For coordinate (0, 0) I need to check squares of side length from 2 to 141
# For coordinate (1, 0) I need to check squares of side length from 2 to 140
# For coordinate (x, y) I need to check squares of side length from 2 to min(141 - x, 141 - y)

####################################################################

traditional_square_count = 0

for x in range(input_columns):
    for y in range(input_columns):
        # print("(" + str(x) + ", " + str(y) + ")")
        for side_length in range(min(input_columns - x, input_columns - y)):
            if side_length > 0 and input_array[x][y] == "#" and input_array[x + side_length][y] == "#" and input_array[x][y + side_length] == "#" and input_array[x + side_length][y + side_length] == "#":
                # print(x, y, side_length)
                traditional_square_count += 1


####################################################################

rotated_square_count = 0

for x in range(input_columns):
    for y in range(input_columns):
        # print("(" + str(x) + ", " + str(y) + ")")

        # Determine eligible square making dimensions
        side_length_list = []
        for horizontal in range(input_columns - y):
            for vertical in range(input_columns - x):
                if x + vertical + horizontal < input_columns and y > 0 and horizontal * vertical > 0 and y - vertical >= 0:
                    side_length_list.append([horizontal, vertical])

        # print(side_length_list)

        for side_length in side_length_list:
            hor = side_length[0]
            ver = side_length[1] 
            
            if input_array[x][y] == "#" and input_array[x + ver][y + hor] == "#" and input_array[x + ver + hor][y + hor - ver] == "#" and input_array[x + hor][y - ver] == "#":
                rotated_square_count += 1
                # print(x, y, side_length)


print("Traditional Square Count: " + str(traditional_square_count))
print("Rotated Square Count: " + str(rotated_square_count))
print("Final Total: " + str(traditional_square_count + rotated_square_count))
