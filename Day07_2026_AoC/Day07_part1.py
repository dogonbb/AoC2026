# read every line from input.txt
with open('input.txt', 'r') as file:
    input = [line.strip() for line in file]


instruc = {}

for string in input:
    current = string.split()
    key = current[0]
    instruc[key] = string

coordinates = {}

def find(string):
    instruction = instruc[string]
    if string in coordinates:
        return coordinates[string]
    if "between" in instruction:
        instruction = instruction.split()
        return (
            (find(instruction[3])[0]+find(instruction[5])[0])/2,
            (find(instruction[3])[1] + find(instruction[5])[1]) / 2
        )
    elif "from" in instruction:
        x,y = instruction.split()[2].split(",")
        CHARA = instruction.split()[4]
        return (
            find(CHARA)[0] + int(x) ,
            find(CHARA)[1] + int(y)
        )
    else:
        return (
            int(instruction.split()[-1].split(",")[0]),
            int(instruction.split()[-1].split(",")[1])
        )

sol = find("SHOVEL")
print(str(int(sol[0])) +  ","+ str(int(sol[1])))
