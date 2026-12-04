# read every line from input.txt
with open('input.txt', 'r') as file:
    input = [line.strip() for line in file]

new_input = ""
for string in input:
    new_input += string

input = [new_input]
sol = 0
for string in input:
    break_i = False
    for i in range(1, len(string) + 1):
        break_j = False
        if break_i: break
        for j in range(0, int(len(string)), 1):
            if break_j: break
            current = ''
            for k in range (j, len(string), i):
                if current == '' and string[k] != '?':
                    current = string[k]
                elif current != string[k] and string[k] != '?':
                    break_j = True
                    break
            if j == int(len(string)) - 1:
                sol += i
                break_i = True

print(sol)