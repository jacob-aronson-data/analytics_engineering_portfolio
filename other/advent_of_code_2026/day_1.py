# list input above here, but will not be replicated here
# for full project info, see https://adventofcode.com/2026/about

id_counts = []

for i in range(0, len(list)):

    target = list[i]

    count = 0

    for j in range(0, len(list)):

        if list[j] == target:
            count += 1

    id_counts.append(count)


maxes = []

current_max = min(id_counts)

for i in range(0, len(list)):
    if id_counts[i] in [current_max, current_max + 1]  and list[i] not in maxes:
        maxes.append(list[i])


product = 1

for i in maxes:
    product = product * i

print(product)
