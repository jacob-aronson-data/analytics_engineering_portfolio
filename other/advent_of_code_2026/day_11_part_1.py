input_array = []
with open("day11.txt") as f:
    for line in f:
        input_array.append(line[:-1].split(" "))

def apply_instruction(acc, instr):

    passed = True
    final_acc = acc
    
    if instr[2] == "acc":
        num1 = acc
    else:
        num1 = instr[2]
    if instr[4] == "acc":
        num2 = acc
    else:
        num2 = instr[4]

    operation = instr[3]

    if operation == "+":
        final_acc = int(num1) + int(num2)
        #print("final acc is " + str(final_acc))
    else:
        final_acc = int(num1) - int(num2)
        #print("final acc is " + str(final_acc))

    if len(instr) == 9:
        
        if instr[6] == "acc":
            num3 = acc
        else:
            num3 = instr[6]
        if instr[8] == "acc":
            num4 = acc
        else:
            num4 = instr[8]

        operation2 = instr[7]

        if operation2 == ">":
            if int(num3) > int(num4):
                passed = True
            else:
                passed = False
        elif operation2 == "<":
            if int(num3) < int(num4):
                passed = True
            else:
                passed = False
        else:
            print("SUPER FAIL")

        # print(num3, operation2, num4, passed)

    if passed:
        return final_acc
    else:
        return acc


latest_acc = 2026

for line in input_array:
    latest_acc = apply_instruction(latest_acc, line)
print(latest_acc)
