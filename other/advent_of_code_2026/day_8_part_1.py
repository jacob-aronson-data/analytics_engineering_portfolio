import math
input_string = "cthspkfg"
pw_start = 10
pw_length = 16

# Generate long key string
for index in range(1, 2000):
    start_string = input_string[index-1:2*index-1]
    input_string += start_string[::-1]
    # Check if we're anywhere near the 10^14 goal (we are not)
    #print(math.log10(len(input_string)))

print(input_string[pw_start - 1: pw_start - 1 + pw_length])
