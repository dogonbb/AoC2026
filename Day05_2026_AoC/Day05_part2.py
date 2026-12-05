# read every line from input.txt
with open('input.txt', 'r') as file:
    input = [line.strip() for line in file]

input = input[0].split()

def add(current, n):
    return int(str(current) + str(n))


def mult(current, n):
    return current * n


def div(current, n):
    return int(current / n)


def rep(current, n, m):
    return int(str(current).replace(str(n), str(m)))


def oc(current):
    return int(oct(current)[2:])


def bksp(current):
    if len(str(current)) == 1:
        return current
    return int(str(current)[:-1])


dic = {i: 0 for i in range(10000)}

dic[0] = 1
while True:
    new_number = [key for key, value in dic.items() if value == 1]
    if not new_number: break
    for number in new_number:

        for op in input:
            current = number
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

            if current < 10000 and dic[current] == 0:
                dic[current] = 1


        dic[number] = 2

calc_numbers = [key for key, value in dic.items() if value == 2]

print(sum(calc_numbers))

