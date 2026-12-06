import networkx as nx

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

dic = {}

for node in set(nodes):
    distances = nx.single_source_shortest_path_length(G, node)
    dic[node] = max(distances.values())
mid = min(dic, key=dic.get)
print(mid)

# boring version :(
center = nx.center(G)
print(center[0])



