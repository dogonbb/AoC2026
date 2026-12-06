import networkx as nx
import matplotlib.pyplot as plt

# read every line from input.txt
with open('input.txt', 'r') as file:
    input = [line.strip() for line in file]


G = nx.Graph()

nodes = []
edges = []

for string in input:
    current = string.split("-")
    arrival = current[1].split(",")
    nodes.append(current[0])
    for node in arrival:
        nodes.append(node)
        edges.append((current[0], node))

G.add_nodes_from(set(nodes))
G.add_edges_from(set(edges))

pos1 = (47,30)
pos2 = (29,59)
pos3 = (56,35)
path_len_1 = len(nx.shortest_path(G, "2026", "1")) - 1
path_len_2 = len(nx.shortest_path(G, "2026", "2")) - 1
path_len_3 = len(nx.shortest_path(G, "2026", "3")) - 1
print(path_len_1)
all_pos_1 = []
for i in range (0, path_len_1 + 1):
    second_range = path_len_1 - i
    all_pos_1.append((pos1[0] - i, pos1[1] - second_range))
    all_pos_1.append((pos1[0] - i, pos1[1] + second_range))
    all_pos_1.append((pos1[0] + i, pos1[1] - second_range))
    all_pos_1.append((pos1[0] + i, pos1[1] + second_range))

all_pos_2 = []
for i in range (0, path_len_2 + 1):
    second_range = path_len_2 - i
    all_pos_2.append((pos2[0] - i, pos2[1] - second_range))
    all_pos_2.append((pos2[0] - i, pos2[1] + second_range))
    all_pos_2.append((pos2[0] + i, pos2[1] - second_range))
    all_pos_2.append((pos2[0] + i, pos2[1] + second_range))

all_pos_3 = []
for i in range (0, path_len_3 + 1):
    second_range = path_len_3 - i
    all_pos_3.append((pos3[0] - i, pos3[1] - second_range))
    all_pos_3.append((pos3[0] - i, pos3[1] + second_range))
    all_pos_3.append((pos3[0] + i, pos3[1] - second_range))
    all_pos_3.append((pos3[0] + i, pos3[1] + second_range))

sol = list(set(all_pos_1) & set(all_pos_2) & set(all_pos_3))
print(sol)

# from the plot (see below) i saw that on one axis there is a distance of 6 and on the other a distance of 7
# between the nodes "2026" and "2"
# note that there were two solutions, i would have tried both, but the first one was right :)
for tup in sol:
    if (abs(tup[0] - pos2[0]) == 6 and abs(tup[1] - pos2[1]) == 7) or( abs(tup[0] - pos2[0]) == 7 and abs(tup[1] - pos2[1]) == 6):
        print(tup)



pos = nx.spectral_layout(G)

colors = [
    "red" if node in {"2026", "1", "2", "3"} else "lightblue"
    for node in G.nodes()
]

nx.draw(G, pos=pos, with_labels=True, node_color=colors)

plt.axis("equal")
plt.show()


