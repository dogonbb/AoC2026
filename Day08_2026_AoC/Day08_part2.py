import sympy as sp

# read every line from input.txt
with open('input.txt', 'r') as file:
    input = [line.strip() for line in file]

seed = input[0].split()[-1]
start = int(input[1].split()[-1]) + 100000000000000
length = int(input[2].split()[-1])

def calc(pos):
    n = len(seed)
    eq = []
    block = sp.Symbol("block", nonnegative=True)

    eq.append(sp.Eq(block * (block + 1) / 2 + n, pos - 1))

    block_int = [sp.floor(x[0]) for x in sp.solve(eq, block)][0]
    start = n + block_int*(block_int+1)/2
    pos_in_block = pos % start
    real_pos = block_int + 1 - pos_in_block + 1
    if block_int + 1 + real_pos - 2 > len(seed) -1 :
        calc(block_int + real_pos)
    else: print(seed[ block_int + 1 + real_pos - 2], end="")



for i in range (start - 1, start - 1 + length):
    calc(i+1)





