def pretty_much_equal(a, b):
    return a == b or a == "?" or b == "?"

def fully_identical_list(input_list):
    for i in range(len(input_list)):
        for j in range(len(input_list)):
            if not pretty_much_equal(input_list[i], input_list[j]):
                return False
    return True

def find_minimum_instruction_length(input): 
  
    for try_length in range(1, len(input)):
        # print("Trying a loop length of " + str(try_length))
        start_position_list = []
       
        for i in range(try_length):
            start_position_list.append(i)
    
        fail_count = 0
        
        for start_position in start_position_list:
            looped_values = []
            check_index = start_position
            while len(input) - 1 >= check_index:
                looped_values.append(input[check_index])
                check_index += try_length
            if not fully_identical_list(looped_values):
                fail_count += 1

        if fail_count == 0:
            return try_length

    return len(input)
                
# test = find_minimum_instruction_length("yrb")
# print(test)

input_array = []

# Part 1:
# Load in line separated data
with open("input.txt") as f:
    for line in f:
        sub_array = []
        for character in line:
            if character in ["r", "o", "y", "g", "b", "v", "?"]:
                sub_array.append(character)
        input_array.append(sub_array)

total_instructions = 0

for line in input_array:
    total_instructions += find_minimum_instruction_length(line)

print("Total instructions required for full list: " + str(total_instructions))

# Part 2:
# Without line breaks
input_without_breaks = []
for line in input_array:
    for character in line:
        input_without_breaks.append(character)

total_non_break_instructions = find_minimum_instruction_length(input_without_breaks)

print("Total instructions without line breaks: " + str(total_non_break_instructions))
