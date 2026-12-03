# read every line from input.txt
with open('input.txt', 'r') as file:
    input = [line.strip() for line in file]

count = 0

for i in range (len(input[0])):
    for j in range (len(input)):
        if input[j][i] == '#':

            for l in range (j, len(input)):
                for k in range(i + 1, len(input[0])):
                    if input[l][k] == '#':
                        pos1_X = k - (l - j)
                        pos1_Y = l + k - i
                        pos2_X =  i - (l - j)
                        pos2_Y =  j + k - i
                        if pos1_Y < len(input) and pos2_X >= 0 and input[pos1_Y][pos1_X] == '#' and input[pos2_Y][pos2_X] == '#':
                            count += 1


print(count)
