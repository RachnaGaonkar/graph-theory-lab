import networkx as nx
import matplotlib.pyplot as plt
import math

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


nodes = list(G.nodes())
dist = {node: math.inf for node in nodes}
prev = {node: None for node in nodes}
visited = set()

dist[source] = 0

steps = []  

while len(visited) < len(nodes):

    current = None
    min_dist = math.inf
    for node in nodes:
        if node not in visited and dist[node] < min_dist:
            min_dist = dist[node]
            current = node

    if current is None:
        break

    visited.add(current)


    for neighbor in G.successors(current):
        weight = G[current][neighbor]['weight']
        if dist[current] + weight < dist[neighbor]:
            dist[neighbor] = dist[current] + weight
            prev[neighbor] = current

  
    current_paths = {}
    for node in nodes:
        path = []
        temp = node
        while temp is not None:
            path.insert(0, temp)
            temp = prev[temp]
        if path and path[0] == source:
            current_paths[node] = path

    steps.append(current_paths)

fig, axes = plt.subplots(3, 3, figsize=(12, 10))
axes = axes.flatten()

for step, paths in enumerate(steps):
    ax = axes[step]

    nx.draw(G, pos, ax=ax, with_labels=True, node_size=1500, node_color='lightblue')

    edge_labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, ax=ax)

    highlight_edges = []
    for path in paths.values():
        for i in range(len(path)-1):
            highlight_edges.append((path[i], path[i+1]))

    nx.draw_networkx_edges(
        G, pos,
        edgelist=highlight_edges,
        edge_color='red',
        width=2,
        ax=ax
    )

    ax.set_title(f"Step {step}\nVisited: {list(visited)[:step+1]}")
    ax.axis('off')

for i in range(len(steps), len(axes)):
    axes[i].axis('off')

plt.suptitle("Dijkstra Manual Step-by-Step", fontsize=16)
plt.tight_layout()
plt.show()

print("Final Distances:")
for node in dist:
    print(f"{node} : {dist[node]}")