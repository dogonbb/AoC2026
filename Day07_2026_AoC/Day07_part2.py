import sympy as sp

# read every line from input.txt
with open('input.txt', 'r') as file:
    input = [line.strip() for line in file]

eq_X = []
eq_Y = []
for string in input:
    if "at" in string:
        eq_X.append(sp.Eq(sp.Symbol(string.split()[0]), int(string.split()[-1].split(",")[0])))
        eq_Y.append(sp.Eq(sp.Symbol(string.split()[0]), int(string.split()[-1].split(",")[1])))
    elif "between" in string:
        eq_X.append(
            sp.Eq(sp.Symbol(string.split()[0]), (sp.Symbol(string.split()[3]) + sp.Symbol(string.split()[5]))/2)
        )
        eq_Y.append(
            sp.Eq(sp.Symbol(string.split()[0]), (sp.Symbol(string.split()[3]) + sp.Symbol(string.split()[5])) / 2)
        )
    elif "from" in string:
        eq_X.append(
            sp.Eq(sp.Symbol(string.split()[0]), sp.Symbol(string.split()[-1])  + int(string.split()[2].split(",")[0]))
        )
        eq_Y.append(
            sp.Eq(sp.Symbol(string.split()[0]) , sp.Symbol(string.split()[-1]) + int(string.split()[2].split(",")[1]))
        )


# note that X means first half of the coordinate, not place X :)

varX = set()

for eq in eq_X:
    varX.update(eq.free_symbols)

sol_X= sp.linsolve(eq_X, list(varX))

sol2_X = dict(zip(varX, next(iter(sol_X))))



varY = set()

for eq in eq_Y:
    varY.update(eq.free_symbols)

sol_Y= sp.linsolve(eq_Y, list(varY))

sol2_Y = dict(zip(varY, next(iter(sol_Y))))



print(str(sol2_X[sp.Symbol("X")])+ ","+  str(sol2_Y[sp.Symbol("X")]))