import networkx as nx
import matplotlib.pyplot as plt

G2 = nx.MultiGraph()

nodes = ["A", "B", "C", "D", "E", "F"]
G2.add_nodes_from(nodes)

edges2 = [
    ("A", "B"), ("A", "B"),
    ("A", "C"), ("B", "C"),
    ("A", "D"), ("B", "F"),
    ("C", "D"), ("C", "E"), ("C", "E"),
    ("C", "F"),
    ("D", "E"), ("E", "F"), ("D", "F"),
]

G2.add_edges_from(edges2)

pos2 = {
    "A": (0, 2),
    "B": (0, 0),
    "C": (2, 1),
    "D": (4, 2),
    "E": (5, 1),
    "F": (4, 0),
}

coloring = nx.coloring.greedy_color(G2, strategy="largest_first")

chromatic_number = max(coloring.values()) + 1

print("Chromatic Number =", chromatic_number)

print("\nVertex Colors:")
for vertex, color in coloring.items():
    print(f"{vertex} --> Color {color}")

color_map = [coloring[node] for node in G2.nodes()]

fig, ax = plt.subplots(figsize=(8, 6))

nx.draw_networkx_nodes(
    G2,
    pos2,
    node_color=color_map,
    cmap=plt.cm.Set3,
    node_size=900,
    edgecolors="black",
    ax=ax
)
nx.draw_networkx_labels(G2, pos2, ax=ax, font_size=12)
straight_edges = [
    ("A", "C"), ("B", "C"),
    ("A", "D"), ("B", "F"),
    ("C", "D"), ("C", "F"),
    ("D", "F"),
    ("D", "E"),
    ("E", "F")
]

nx.draw_networkx_edges(
    G2,
    pos2,
    edgelist=straight_edges,
    width=2,
    ax=ax
)

nx.draw_networkx_edges(
    G2,
    pos2,
    edgelist=[("A", "B")],
    connectionstyle="arc3,rad=0.35",
    width=2,
    ax=ax
)

nx.draw_networkx_edges(
    G2,
    pos2,
    edgelist=[("A", "B")],
    connectionstyle="arc3,rad=-0.35",
    width=2,
    ax=ax
)

nx.draw_networkx_edges(
    G2,
    pos2,
    edgelist=[("C", "E")],
    connectionstyle="arc3,rad=0.3",
    width=2,
    ax=ax
)

nx.draw_networkx_edges(
    G2,
    pos2,
    edgelist=[("C", "E")],
    connectionstyle="arc3,rad=-0.3",
    width=2,
    ax=ax
)

edge_labels2 = {}
i = 1

for u, v, k in G2.edges(keys=True):
    edge_labels2[(u, v, k)] = f"e{i}"
    i += 1

nx.draw_networkx_edge_labels(
    G2,
    pos2,
    edge_labels=edge_labels2,
    font_size=8,
    ax=ax
)
plt.title(f"Vertex Coloring (Chromatic Number = {chromatic_number})")
plt.axis("off")
plt.tight_layout()
plt.show()