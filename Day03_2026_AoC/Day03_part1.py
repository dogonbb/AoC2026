# read every line from input.txt
with open('input.txt', 'r') as file:
    input = [line.strip() for line in file]

count = 0
for i in range (len(input[0])):
    for j in range (len(input)):
        if input[j][i] == '#':
            for k in range (i + 1, len(input[0])):
                if input[j][k] == '#':
                    size = k - i
                    if j + size < len(input) and input[j + size][k] == '#' and input[j + size][i] == '#':
                        count+=1


print(count)
