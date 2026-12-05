from itertools import product

# read every line from input.txt
with open('input.txt', 'r') as file:
    input = [line.strip() for line in file]

input = input[0].split()


def add(current, n):
    return int(str(current) + str(n))

def mult(current, n):
    return current * n

def div(current, n):
    return int(current/n)

def rep(current, n, m):
    return int(str(current).replace(str(n), str(m)))

def oc(current):
    return int(oct(current)[2:])

def bksp(current):
    if len(str(current)) == 1:
        return current
    return int(str(current)[:-1])

all_per = list(product(input, repeat=3))
all_per.extend(list(product(input, repeat=2)))
all_per.extend(list(product(input, repeat=1)))
sol = []

for per in all_per:


    current = 0
    for op in per:
        if op[0] == '[' and op[2] == ']':
            current = add(current, int(op[1]))
        elif op[1] == '*':
            current = mult(current, int(op[2]))
        elif op[1] == '/':
            current = div(current, int(op[2]))
        elif op[2] == '-':
            current = rep(current, int(op[1]), int(op[4]))
        elif op[1] == 'o':
            current = oc(current)
        else:
            current = bksp(current)
    sol.append(current)

sol_number = sum(set(sol))

print(sol_number)