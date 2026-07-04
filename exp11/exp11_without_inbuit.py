import networkx as nx
import matplotlib.pyplot as plt

# ── GRAPH SETUP ──────────────────────────────────────────────────────────────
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

# ── MANUAL GREEDY COLORING ────────────────────────────────────────────────────
coloring = {}
for node in G2.nodes():
    used_colors = set()
    for neighbor in G2.neighbors(node):
        if neighbor in coloring:
            used_colors.add(coloring[neighbor])
    color = 0
    while color in used_colors:
        color += 1
    coloring[node] = color

print("\nVertex Coloring:\n")
for node in sorted(coloring):
    print(f"{node} --> Color {coloring[node]}")

chromatic_number = max(coloring.values()) + 1
print(f"\nChromatic Number = {chromatic_number}")

# ── COLORS ────────────────────────────────────────────────────────────────────
colors = {0: "#7BAFD4", 1: "#C0C0C0", 2: "#6DBF9E", 3: "#F5D76E"}
node_colors = [colors[coloring[node]] for node in G2.nodes()]

# ── DRAWING ──────────────────────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(10, 7))

nx.draw_networkx_nodes(G2, pos2, node_size=1400, node_color=node_colors,
                       edgecolors='black', linewidths=1.5, ax=ax)
nx.draw_networkx_labels(G2, pos2, font_size=14, font_weight='bold', ax=ax)

straight_edges = [
    ("A", "C"), ("B", "C"),
    ("A", "D"), ("B", "F"),
    ("C", "D"), ("C", "F"),
    ("D", "F"), ("D", "E"), ("E", "F"),
]
nx.draw_networkx_edges(G2, pos2, edgelist=straight_edges, width=2, ax=ax, edge_color='black')

nx.draw_networkx_edges(G2, pos2, edgelist=[("A", "B")],
                       connectionstyle="arc3,rad=0.35", width=2, ax=ax, edge_color='black')
nx.draw_networkx_edges(G2, pos2, edgelist=[("A", "B")],
                       connectionstyle="arc3,rad=-0.35", width=2, ax=ax, edge_color='black')

nx.draw_networkx_edges(G2, pos2, edgelist=[("C", "E")],
                       connectionstyle="arc3,rad=0.3", width=2, ax=ax, edge_color='black')
nx.draw_networkx_edges(G2, pos2, edgelist=[("C", "E")],
                       connectionstyle="arc3,rad=-0.3", width=2, ax=ax, edge_color='black')

# ── EDGE LABELS ───────────────────────────────────────────────────────────────
edge_labels2 = {}
for i, (u, v, k) in enumerate(G2.edges(keys=True), start=1):
    edge_labels2[(u, v, k)] = f"e{i}"
nx.draw_networkx_edge_labels(G2, pos2, edge_labels=edge_labels2, font_size=9, ax=ax)

plt.title(f"Vertex Coloring (Chromatic Number = {chromatic_number})", fontsize=14)
plt.xlim(-1, 6.5)
plt.ylim(-1, 3.5)
plt.axis('off')
plt.tight_layout()
plt.show()