# read every line from input.txt
with open('input.txt', 'r') as file:
    input = [list(line.strip()) for line in file]


def up(x, y):
    if y == 0: return False
    char_to_check = input[y - 1][x]

    if char_to_check == "#" or char_to_check == "-" or char_to_check == "J" or char_to_check == "L"  or char_to_check == ".": return False
    if char_to_check == "F" or char_to_check == "|" or char_to_check == "7": return True

def right(x, y):
    if x == len(input[0]) - 1: return False
    char_to_check = input[y][x + 1]

    if char_to_check == "#" or char_to_check == "|" or char_to_check == "L" or char_to_check == "F" or char_to_check == "." : return False
    if char_to_check == "J" or char_to_check == "-" or char_to_check == "7" : return True

def down(x, y):
    if y == len(input[0]) - 1: return False
    char_to_check = input[y + 1][x]

    if char_to_check == "#" or char_to_check == "-" or char_to_check == "7" or char_to_check == "F"  or char_to_check == ".": return False
    if char_to_check == "L" or char_to_check == "|" or char_to_check == "J": return True

def left(x, y):
    if x == 0: return False
    char_to_check = input[y][x - 1]

    if char_to_check == "#" or char_to_check == "|" or char_to_check == "J" or char_to_check == "7"  or char_to_check == ".": return False
    if char_to_check == "L" or char_to_check == "-" or char_to_check == "F": return True



def up_with_point(x, y):
    if y == 0: return False
    char_to_check = input[y - 1][x]

    if char_to_check == "#" or char_to_check == "-" or char_to_check == "J" or char_to_check == "L" : return False
    if char_to_check == "F" or char_to_check == "|" or char_to_check == "7" or char_to_check == ".": return True

def right_with_point(x, y):
    if x == len(input[0]) - 1: return False
    char_to_check = input[y][x + 1]

    if char_to_check == "#" or char_to_check == "|" or char_to_check == "L" or char_to_check == "F" : return False
    if char_to_check == "J" or char_to_check == "-" or char_to_check == "7" or char_to_check == ".": return True

def down_with_point(x, y):
    if y == len(input[0]) - 1: return False
    char_to_check = input[y + 1][x]

    if char_to_check == "#" or char_to_check == "-" or char_to_check == "7" or char_to_check == "F" : return False
    if char_to_check == "L" or char_to_check == "|" or char_to_check == "J" or char_to_check == ".": return True

def left_with_point(x, y):
    if x == 0: return False
    char_to_check = input[y][x - 1]

    if char_to_check == "#" or char_to_check == "|" or char_to_check == "J" or char_to_check == "7" : return False
    if char_to_check == "L" or char_to_check == "-" or char_to_check == "F" or char_to_check == ".": return True




old = []

while old != input:
    old = []
    for list in input:
        old.append(list.copy())

    for i in range (len(input)):
        for j in range (len(input[0])):
            if input[i][j] == ".":
                u = up(j, i)
                r = right(j, i)
                d = down(j, i)
                l = left(j, i)
                if u and r and not d and not l:
                    input[i][j] = "L"
                elif r and d and not l and not u:
                    input[i][j] = "F"
                elif d and l and not u and not r:
                    input[i][j] = "7"
                elif l and u and not r and not d:
                    input[i][j] =  "J"
                elif r and l and not u and not d:
                    input[i][j] =  "-"
                elif u and d and not r and not l:
                    input[i][j] = "|"

                u = up_with_point(j, i)
                r = right_with_point(j, i)
                d = down_with_point(j, i)
                l = left_with_point(j, i)
                if u and r and not d and not l:
                    input[i][j] = "L"
                elif r and d and not l and not u:
                    input[i][j] = "F"
                elif d and l and not u and not r:
                    input[i][j] = "7"
                elif l and u and not r and not d:
                    input[i][j] =  "J"
                elif r and l and not u and not d:
                    input[i][j] =  "-"
                elif u and d and not r and not l:
                    input[i][j] = "|"

for list in input:
    print(list)

sol = 0
times = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
    "#": 0,
    ".": 0
}
for i in range (len(input)):
    for j in range (len(input[0])):
        sol += (1 + i + j*1000)*times[input[i][j]]

print(sol)
