
def update(start_number, button):
    if "*" in button:
        multiplication_factor = int(button[1:])
        result =  start_number * multiplication_factor
    elif "/" in button:
        division_factor = int(button[1:])
        result =  int(start_number / division_factor)
    elif button == "oct":
        result =  int(format(start_number, 'o'))
    elif button == "bksp":
        result =  int(start_number / 10)
    elif ">" in button:
        pre_arrow_value = ""
        post_arrow_value = ""
        we_have_already_hit_the_arrow = False
        for char in button:
            if we_have_already_hit_the_arrow and char in "01234566789":
                post_arrow_value += char
            elif char in "01234566789":
                pre_arrow_value += char
            if char in "->":
                we_have_already_hit_the_arrow = True

        # break down start number and replace values
        digit_list = []
        num_string = str(start_number)
        for digit in num_string:
            if digit == pre_arrow_value:
                digit_list.append(post_arrow_value)
            else:
                digit_list.append(digit)

        result = ""
        for digit in digit_list:
            result += digit

        result =  int(result)
    else:
        result =  start_number * 10 + int(button)

    if result > 9999:
        return start_number
    else:
        return result

test_instructions = ["9", "*9", "/2", "1->9",  "oct", "bksp"]
real_instructions = ["0->2", "bksp", "4", "oct", "1->9", "/2", "*8", "*5", "9"]
instructions = real_instructions

possible_result_list = []

# Three buttons (hardcoded)
for instr1 in instructions:
    run1 = update(0, instr1)
    if run1 not in possible_result_list:
        possible_result_list.append(run1)
    for instr2 in instructions:
        run1 = update(0, instr1)
        run2 = update(run1, instr2)
        if run2 not in possible_result_list:
            possible_result_list.append(run2)
        for instr3 in instructions:
            run1 = update(0, instr1)
            run2 = update(run1, instr2)
            run3 = update(run2, instr3)
            if run3 not in possible_result_list:
                possible_result_list.append(run3)

print("The sum of the numbers reachable using 3 button presses is " + str(sum(possible_result_list)))

combos_we_have_already_tried = []
possible_result_list = [0]

# print("Let's get started!")
for num in possible_result_list:
    for instr in instructions:
        combo = [num, instr]
        # print(combo)
        if combo not in combos_we_have_already_tried:
            if update(num, instr) not in possible_result_list:
                possible_result_list.append(update(num, instr))
            combos_we_have_already_tried.append(combo)

print("The sum of the numbers reachable using any number of button presses is " + str(sum(possible_result_list)))
