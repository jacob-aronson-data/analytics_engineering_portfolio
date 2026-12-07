def coordinate_string_to_int(instr):
    update_coordinates = instr.split(",")
    for i in range(2):
        if update_coordinates[i][0] == "+":
            update_coordinates[i] = int(update_coordinates[i][1:])
        else:
            update_coordinates[i] = int(update_coordinates[i])
    return update_coordinates

# Load in data
input_array = []
with open("day_7.txt") as f:
    for line in f: 
        input_array.append(line[:-1].split(" "))

# print(input_array)

locations_dictionary = []
known_locations = []

iter = 0
for i in range(50):
# while "X" not in known_locations:
    for instruction in input_array:
        if instruction[2] == "at":
            if instruction[0] not in known_locations:
                locations_dictionary.append([instruction[0], coordinate_string_to_int(instruction[3])])
                known_locations.append(instruction[0])

        elif instruction[3] == "from" and instruction[4] in known_locations:
            update_coordinates = coordinate_string_to_int(instruction[2])

            for entry in locations_dictionary:
                if entry[0] == instruction[4]:
                    final_location = [entry[1][0] + update_coordinates[0], entry[1][1] + update_coordinates[1]]

            if instruction[0] not in known_locations:
                locations_dictionary.append([instruction[0], final_location])
                known_locations.append(instruction[0])

        elif instruction[2] == "between" and instruction[3] in known_locations and instruction[5] in known_locations:
            
            # get location 1
            for entry in locations_dictionary:
                if entry[0] == instruction[3]:
                    location1 = [entry[1][0], entry[1][1]]

            # get location 2
            for entry in locations_dictionary:
                if entry[0] == instruction[5]:
                    location2 = [entry[1][0], entry[1][1]]

            final_location = [(location1[0] + location2[0]) / 2, (location1[1] + location2[1]) / 2]

            if instruction[0] not in known_locations:
                locations_dictionary.append([instruction[0], final_location])
                known_locations.append(instruction[0])

        # Missed some indirect connections



    #iter += 1
    #print(iter)
    #print("Found locations: " + str(len(known_locations)))


# Remaining unsolved ones


