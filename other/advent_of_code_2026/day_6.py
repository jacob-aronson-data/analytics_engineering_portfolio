# Instruction Parsing Function
def parse_instruction(input):
    light_id = ""
    connections_list = []
    connection_string = ""
    pre_hyphen = True

    char_count = 0

    for char in input:
        if char == "-" or not pre_hyphen:
            pre_hyphen = False
        if pre_hyphen:
            light_id += char
        elif char not in ",-":
            connection_string += char
        elif char == ",":
            connections_list.append(int(connection_string))
            connection_string = ""
    if "\n" in connection_string:
        connections_list.append(int(connection_string[:-1]))
    else:
        connections_list.append(int(connection_string))

    return [int(light_id), connections_list]


# Load in data
input_array = []
with open("day_6_input.txt") as f:
    for line in f:
        sub_array = []
        for character in line:
            sub_array.append(character)
        input_array.append(sub_array)

instructions = []
for row in input_array:
    instructions.append(parse_instruction(row))


# Get all unique light IDs
ids = []
for row in input_array:
    parsed = parse_instruction(row)
    ids.append(int(parsed[0]))
for row in input_array:
    parsed = parse_instruction(row)
    for id in parsed[1]:
        ids.append(int(id))

all_ids = []

for id in ids:
    if id not in all_ids:
        all_ids.append(id)

# Compile instructions light-by-light
compiled_instructions = []

for id in all_ids:
    connections = []
    for row in instructions:
        if int(row[0]) == id:
            for j in row[1]:
                connections.append(j)
        elif id in row[1]:
            connections.append(row[0])
    compiled_instructions.append([id, connections])

# Remove outer most row iteratively
removed = []
removal_rings = []
side_length_15_removals = []
side_length_13_removals = []

# Part 1 solution. We also discover IDs 1 and 3 are on the side length 33 square and ID 2026 is on the side length 15 square.
for i in range(1, 21):
    
    to_be_removed = []

    for instr in compiled_instructions:
        connection_count = 0
        for id in instr[1]:
            if id not in removed:
                connection_count += 1
        if connection_count < 4 and instr[0] not in removed:
            to_be_removed.append(instr[0])

    for id in to_be_removed:
        removed.append(id)

    if 1 in to_be_removed:
        print("We found 1 on a ring with " + str(len(to_be_removed) / 4 + 1) + str(" lights on each side"))
        

    if 3 in to_be_removed:
        print("We found 3 on a ring with " + str(len(to_be_removed) / 4 + 1) + str(" lights on each side"))
    if 2026 in to_be_removed:
        print("We found 2026 on a ring with " + str(len(to_be_removed) / 4 + 1))
        for id in to_be_removed:
            side_length_15_removals.append(id)

    if len(to_be_removed) / 4 + 1 == 13:
        for id in to_be_removed:
            side_length_13_removals.append(id)

    
    

    removal_rings.append([i, to_be_removed])

# Last remaining ID
for id in all_ids:
    if id not in removed:
        print("The last remaining id is " + str(id))

# Part 2: Coordinates

# Find the corners of the side length 15 square
print("The corners of the side length 15 square are:")
for instr in compiled_instructions:

    in_contact_with_side_length_13 = False

    if instr[0] in side_length_15_removals:
        for id in instr[1]:
            if id in side_length_13_removals:
                in_contact_with_side_length_13 = True
        if in_contact_with_side_length_13 == False:
            print(instr[0])

# Put together the sequence of the side length 15 square.
# We discover that there is a link 419 - 1043 - 2026, where 419 is a corner
start_id = 419
included_in_chain = [start_id]
chain = str(start_id) + " - "
count = 0
for i in range(500):
    # get associated instructions
    for instr in compiled_instructions:
        if instr[0] == start_id:
            current_next_step = -1
            for id in instr[1]:
                if id in side_length_15_removals and id not in included_in_chain:
                    if id > current_next_step:
                        current_next_step = id
            included_in_chain.append(current_next_step)
            start_id = current_next_step
            chain += str(current_next_step) + " - "
            count += 1

print("The chain is " + chain)

# The below is a function that can take two IDs and find the minimal distance
# This is used to find that the nearest length-15 corner to ID 1 is ID1310
# This lets us know that ID1310 is at 47,39

# Using the chain, we can see that ID2026 is 2 lights past the opposite corners
# For the rest of the logic, see the attached diagram

# This function was used for various testing

start = 1
target = 1310
reachable_ids = [start]
iteration = 0
found = False
while found == False:
    iteration += 1
    to_be_appended = []
    for instr in compiled_instructions:
        if instr[0] in reachable_ids:
            for j in instr[1]:
                to_be_appended.append(j)
    for i in to_be_appended:
        reachable_ids.append(i)
    if target in reachable_ids:
        print("We found " + str(target) + ", yay! The earliest you can reach it is on step " + str(iteration))
        found = True
    
