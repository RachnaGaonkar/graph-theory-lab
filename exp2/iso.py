import networkx as nx
import matplotlib.pyplot as plt
from networkx.algorithms import isomorphism

G1 = nx.Graph()

G1_edges = [
    ('A','B'), ('B','F'),  ('B','H'),('F','H'), ('H','I'),
    ('I','C'), ('C','A'),
    ('C','G'),('C','D'), ('G','D'), ('D','A'),
    ('G','E'), ('D','E'),
    ('E','F'),('G','I')
]

G1.add_edges_from(G1_edges)

pos1 = {
    'A': (1.18,3.8), 'B': (3.7,3.4), 'F': (2.6,2),
    'H': (3,0), 'I': (1,0), 'C': (0,2),
    'G': (1.01,1.734), 'D': (1,2.5), 'E': (1.6,2.04)
}

G2 = nx.Graph()

G2_edges = [
    (1,2), (2,5), (5,8), (8,9),(1,3),(3,4),
    (9,7), (7,4), (4,1),(1,6),(2,6),
     (3,2),(3,5),(7,8),
     (6,9)
]

G2.add_edges_from(G2_edges)

pos2 = {
    1:(2,4), 2:(4,4), 5:(4.101,3.274), 8:(4,1.7),
    9:(2.7,1.245), 7:(1.9,1.5), 4:(1.4,3.01),
    3:(2.7,3.6), 6:(2.7,2.6)
}


plt.figure(figsize=(10,5))

plt.subplot(121)
nx.draw(G1, pos1, with_labels=True, node_color='lightblue', node_size=900)
plt.title("Graph 1")
print("Graph 1 edges:", G1.number_of_edges())
print("Graph 1 nodes:", G1.number_of_nodes())
print("degree of each node:", dict(G1.degree()))

cycles = nx.cycle_basis(G1)

print("Cycles in the graph:")
for cycle in cycles:
    print(cycle)

plt.subplot(122)
nx.draw(G2, pos2, with_labels=True, node_color='lightgreen', node_size=900)
plt.title("Graph 2")
print("Graph 2 edges:", G2.number_of_edges())
print("Graph 2 nodes:", G2.number_of_nodes())
print("degree of each node:", dict(G2.degree()))

cycles = nx.cycle_basis(G2)

print("Cycles in the graph:")
for cycle in cycles:
    print(cycle)

GM = isomorphism.GraphMatcher(G1, G2)

if GM.is_isomorphic():
    print("The graphs are ISOMORPHIC")
    print("Bijection mapping (G1 → G2):")
    print(GM.mapping)
else:
    print("The graphs are NOT isomorphic")

plt.show()