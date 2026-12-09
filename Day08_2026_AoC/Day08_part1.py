# read every line from input.txt
with open('input.txt', 'r') as file:
    input = [line.strip() for line in file]

seed = input[0].split()[-1]
start = int(input[1].split()[-1])
length = int(input[2].split()[-1])


string = seed
i = 0
while True:
    if len(string) >= length + start: break
    sub = string[i:2*i + 1]
    string = string + sub[::-1]
    i += 1

print(string[start-1:start+length-1])
