# read every line from input.txt
with open('input.txt', 'r') as file:
    input = [line.strip() for line in file]

fields = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}
steps =0
if input[0][0] == "r":
    steps = 6
else: steps = fields[input[0][0]]

for i in range (len(input[0]) - 1):
    current = input[0][i]
    next = input[0][i + 1]
    stepsize = (fields[next] - fields[current]) % 6
    if stepsize == 0:
        stepsize = 6
    steps += stepsize

print(steps)