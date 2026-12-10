# read every line from input.txt
with open('input.txt', 'r') as file:
    input = [(line.strip()) for line in file]


fields = [[]]

counter = 0

for i in range(len(input)):
    if input[i] != "":
        fields[counter].append(input[i])
    else:
        fields.append([])
        counter += 1

def bfs(field, x, y):
    vis = []
    q = [(x,y, 0)]

    while q:
        e = q.pop()

        ex = e[0]
        ey = e[1]
        vis.append((ex, ey))
        path = e[2]
        if field[ey][ex] == "S": return path
        if field[ey][ex + 1] != "#" and (ex + 1, ey) not in vis:
            q.append((ex + 1, ey, path + 1))
        if field[ey][ex - 1] != "#" and (ex - 1, ey) not in vis:
            q.append((ex - 1, ey, path + 1))
        if field[ey + 1][ex] != "#" and (ex, ey + 1) not in vis:
            q.append((ex, ey + 1, path + 1))
        if field[ey - 1][ex] != "#" and (ex, ey - 1) not in vis:
            q.append((ex, ey - 1, path + 1))



sol = 1
for field in fields:
    field_sol = 0
    for i in range(len(field)):
        for j in range(len(field[0])):
            if field[i][j] == "@":
                field_sol += bfs(field, j, i)
    sol *= field_sol

print(sol)