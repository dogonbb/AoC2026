# read every line from input.txt
with open('input.txt', 'r') as file:
    input = [line.strip() for line in file]


# assuming that we have each char at least one time
# we can go every time 6 steps but we have to downsize 6 times (each time when switching colors)
# so we should be able to calculate it by: 6 * amount_fields - 6
# by manual checking i found out that there is no green :)
# so we have to substract 5 as we jump over one downsizing step

steps = len(input[0]) * 6 - 5

print(steps)