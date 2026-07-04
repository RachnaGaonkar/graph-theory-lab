import networkx as nx
import matplotlib.pyplot as plt

G = nx.DiGraph()

edges = [
    (0,1,4),(0,7,5),(1,7,11),(1,2,8),
    (2,3,7),(2,8,2),(2,5,4),
    (3,4,9),(3,5,14),
    (4,5,10),
    (5,6,2),
    (6,7,1),(6,8,6),
    (7,8,7)
]

G.add_weighted_edges_from(edges)

source = 0

pos = {
    0: (0, 2),
    1: (1, 3),
    2: (2.96, 3.04),
    3: (5.02, 2.94),
    4: (6.15, 1.84),
    5: (4.91, -0.04),
    6: (3, 0.20),
    7: (0.98,0.16),
    8: (3.01, 1.63)
}

paths = nx.single_source_dijkstra_path(G, source)
distances = nx.single_source_dijkstra_path_length(G, source)

plt.figure(figsize=(8,6))

nx.draw(G, pos, with_labels=True, node_size=1500, node_color='lightblue')

edge_labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)

highlight_edges = []
for path in paths.values():
    for i in range(len(path)-1):
        highlight_edges.append((path[i], path[i+1]))

nx.draw_networkx_edges(
    G, pos,
    edgelist=highlight_edges,
    edge_color='red',
    width=2
)

print("Shortest Paths from Source:", source)
for node in paths:
    print(f"{source} → {node}: Path = {paths[node]}, Cost = {distances[node]}")

plt.title("Dijkstra Shortest Paths (Final Result)")
plt.axis('off')
plt.show()