import networkx as nx
import matplotlib.pyplot as plt

matrix = [
    [0, 34, 32, 40, 17, 41],
    [34, 0, 3, 19, 11, 44],
    [32, 3, 0, 42, 4, 27],
    [40, 19, 42, 0, 30, 26],
    [17, 11, 4, 30, 0, 16],
    [41, 44, 0, 26, 16, 0]
]

labels = ['A', 'B', 'C', 'D', 'E', 'F']
n = len(matrix)

# Build original graph
G = nx.Graph()
for i in range(n):
    for j in range(i+1, n):
        if matrix[i][j] != 0:
            G.add_edge(labels[i], labels[j], weight=matrix[i][j])

# Built-in MST function
mst = nx.minimum_spanning_tree(G)

pos = {
    'A': (0, 1),
    'B': (1, 1.5),
    'C': (2, 1),
    'D': (2, 0),
    'E': (1, -0.5),
    'F': (0, 0)
}

plt.figure(figsize=(12, 5))

# Original Graph
plt.subplot(1, 2, 1)
nx.draw(G, pos, with_labels=True, node_size=1000, node_color='lightblue')
edge_labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
plt.title("Original Graph")

# MST
plt.subplot(1, 2, 2)
nx.draw(mst, pos, with_labels=True, node_size=1000, node_color='lightgreen', edge_color='red', width=2)
edge_labels_mst = nx.get_edge_attributes(mst, 'weight')
nx.draw_networkx_edge_labels(mst, pos, edge_labels=edge_labels_mst)
plt.title("Minimum Spanning Tree (Kruskal's)")

plt.tight_layout()
plt.show()

# Print MST edges and total weight
print("MST Edges:")
total = 0
for u, v, d in mst.edges(data=True):
    print(f"  {u} -- {v}  weight: {d['weight']}")
    total += d['weight']
print(f"Total MST Weight: {total}")