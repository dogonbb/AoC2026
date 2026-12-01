# read every line from input.txt
with open('input.txt', 'r') as file:
    input = [int( line.strip()) for line in file]

map = {}
max = max(input)
for i in range(max + 1):
    map[i] = 0

for i in range(len(input)):
    map[input[i]] += 1

ms = []

for i in range(len(map)):
    if map[i] == 0:
        map[i] = 10000

for i in range(3):
    m = sorted(map, key=map.get, reverse=False)[0]
    print(m)
    ms.append(m)
    map[m] = 100000

print(ms[0] * ms[1] * ms[2])