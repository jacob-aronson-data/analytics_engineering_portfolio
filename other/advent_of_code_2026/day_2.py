def maximize_path_length(input_list):

    maximized_path_instructions = []

    maximized_path_instructions.append("r")
    input_list.remove("r")

    while len(input_list) > 0:

        most_recent_instruction = maximized_path_instructions[len(maximized_path_instructions) - 1]

        if most_recent_instruction == "r":
            if "r" in input_list:
                maximized_path_instructions.append("r")
                input_list.remove("r")
            elif "v" in input_list:
                maximized_path_instructions.append("v")
                input_list.remove("v")
            elif "b" in input_list:
                maximized_path_instructions.append("b")
                input_list.remove("b")
            elif "g" in input_list:
                maximized_path_instructions.append("g")
                input_list.remove("g")
            elif "y" in input_list:
                maximized_path_instructions.append("y")
                input_list.remove("y")
            elif "o" in input_list:
                    maximized_path_instructions.append("o")
                    input_list.remove("o")
        elif most_recent_instruction == "o":
            if "o" in input_list:
                maximized_path_instructions.append("o")
                input_list.remove("o")
            elif "r" in input_list:
                maximized_path_instructions.append("r")
                input_list.remove("r")
            elif "v" in input_list:
                maximized_path_instructions.append("v")
                input_list.remove("v")
            elif "b" in input_list:
                maximized_path_instructions.append("b")
                input_list.remove("b")
            elif "g" in input_list:
                maximized_path_instructions.append("g")
                input_list.remove("g")
            elif "y" in input_list:
                maximized_path_instructions.append("y")
                input_list.remove("y")
        elif most_recent_instruction == "y":
            if "y" in input_list:
                maximized_path_instructions.append("y")
                input_list.remove("y")
            elif "o" in input_list:
                maximized_path_instructions.append("o")
                input_list.remove("o")
            elif "r" in input_list:
                maximized_path_instructions.append("r")
                input_list.remove("r")
            elif "v" in input_list:
                maximized_path_instructions.append("v")
                input_list.remove("v")
            elif "b" in input_list:
                maximized_path_instructions.append("b")
                input_list.remove("b")
            elif "g" in input_list:
                maximized_path_instructions.append("g")
                input_list.remove("g")
        elif most_recent_instruction == "g":
            if "g" in input_list:
                maximized_path_instructions.append("g")
                input_list.remove("g")
            elif "y" in input_list:
                maximized_path_instructions.append("y")
                input_list.remove("y")
            elif "o" in input_list:
                maximized_path_instructions.append("o")
                input_list.remove("o")
            elif "r" in input_list:
                maximized_path_instructions.append("r")
                input_list.remove("r")
            elif "v" in input_list:
                maximized_path_instructions.append("v")
                input_list.remove("v")
            elif "b" in input_list:
                maximized_path_instructions.append("b")
                input_list.remove("b")
        elif most_recent_instruction == "b":
            if "b" in input_list:
                maximized_path_instructions.append("b")
                input_list.remove("b")  
            elif "g" in input_list:
                maximized_path_instructions.append("g")
                input_list.remove("g")
            elif "y" in input_list:
                maximized_path_instructions.append("y")
                input_list.remove("y")
            elif "o" in input_list:
                maximized_path_instructions.append("o")
                input_list.remove("o")
            elif "r" in input_list:
                maximized_path_instructions.append("r")
                input_list.remove("r")
            elif "v" in input_list:
                maximized_path_instructions.append("v")
                input_list.remove("v")
        elif most_recent_instruction == "v":
            if "v" in input_list:
                maximized_path_instructions.append("v")
                input_list.remove("v")
            elif "b" in input_list:
                maximized_path_instructions.append("b")
                input_list.remove("b")  
            elif "g" in input_list:
                maximized_path_instructions.append("g")
                input_list.remove("g")
            elif "y" in input_list:
                maximized_path_instructions.append("y")
                input_list.remove("y")
            elif "o" in input_list:
                maximized_path_instructions.append("o")
                input_list.remove("o")
            elif "r" in input_list:
                maximized_path_instructions.append("r")
                input_list.remove("r")

    return maximized_path_instructions

track = []

for i in range(0, 123456):
    track.append("r")
    track.append("o")
    track.append("y")
    track.append("g")
    track.append("b")
    track.append("v")

instruction = "yybboovybrybvvroyorobrbvyyvyobvbyooyryoybbbyyborybobrbyoyovbbrvybovybvroyyobbvrobbrovryvvbovybrvobbyyybovbyyyoyrobrroryrboboyrvyrbroyyvooroyooobyboovrbbbbbovobbyroobrovyrvyrybobyybyybvovooovyvrorbvbvbyoyvbovrooyvvyovyyvrbvvyboyrbrvbrovbovrbvvoooryyvvoooybyyvrryroybbbbovvrrbvboobvobvvvvooobvbyrovovboooyorrbvrvoooybyyvoovobbyvooybybbovrobbvrbboyybvbobvvyvvbrbybobybbrvvbbvbvyoobovvyboboyobboovoooboyoobbvobbbybbooyyovyyvovbvoyvrooyorobrbobboyobrybrooovyyrrboovbbbvryyorboyyyboyybbvbbvvrbrobyoooyovooyybooooybvobbbobvoyyrrobybvbybboybybybyyobovyorbobbvvvvbvrvvoyovovobvvoobyryrrvyybyvoyooyyoboyyvyoobvrrrvrybbrbbvbbyyvoyooyvobvbrvbobryrvobvvvooyvoryybbbbyroryoooybbvbrvrbvooroyoboobyvobvvvyybyvoroobyoyboooybrorbrbrrvbvoybrvovooyyoobbvbvvbvoovvbyborvovborbbbbbrbvbybovyyryvobrbyvyvbvryvrboybororobybybbbooybvbbvboyrbbbryboyvvybvbvyvvovybyyoyrrbrbvryovvbybovvobbvoyoobyoyvoyoybbybvbybyyobyorvvobybovvyvbroyororbybvvbyrbboyrovoyobbbb"

# TEST instruction = "rvvvbg"

instruction_list = []

for i in range(0, len(instruction)):
    instruction_list.append(instruction[i])

# TEST print(instruction_list)

instruction = maximize_path_length(instruction_list)

print(instruction)

total_steps_taken = 0
current_instruction_index = 0
final_instruction_index = len(instruction) - 1

while current_instruction_index <= final_instruction_index:

    instruction_satisfied = False

    while instruction_satisfied == False:
        if track[total_steps_taken] == instruction[current_instruction_index] and total_steps_taken != 0:
            current_instruction_index += 1
            total_steps_taken += 1
            instruction_satisfied = True
        else:
            total_steps_taken += 1

print(total_steps_taken - 1)



