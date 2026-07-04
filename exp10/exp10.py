import networkx as nx
import matplotlib.pyplot as plt
from networkx.algorithms.approximation import traveling_salesman_problem

fig, axes = plt.subplots(2, 2, figsize=(18, 12))

G1 = nx.Graph()

edges_a = [
    ("V1","V2"), ("V2","V3"),
    ("V3","V4"), ("V4","V1"),
    ("V1","V5"), ("V2","V5"),
    ("V3","V5"), ("V4","V5")
]

G1.add_edges_from(edges_a)

pos_G1 = {
    "V1": (0, 1),
    "V2": (1, 2),
    "V3": (2, 1),
    "V4": (1, 0),
    "V5": (1, 1)
}

nx.draw_networkx(G1, pos_G1, ax=axes[0, 0],
                 node_size=1000, node_color="white", edgecolors="black")
axes[0, 0].set_title("Original Graph 1")
axes[0, 0].axis("off")

cycle1 = traveling_salesman_problem(G1, cycle=True)

print("Graph 1 Hamiltonian Circuit:")
print(" -> ".join(cycle1))

nx.draw_networkx(G1, pos_G1, ax=axes[0, 1],
                 node_size=1000, node_color="white", edgecolors="black")

cycle_edges1 = list(zip(cycle1, cycle1[1:]))

nx.draw_networkx_edges(G1, pos_G1, edgelist=cycle_edges1,
                       edge_color="red", width=3, ax=axes[0, 1])

axes[0, 1].set_title("Hamiltonian Cycle - Graph 1")
axes[0, 1].axis("off")

G2 = nx.Graph()

edges_b = [
    ("V1","V2"), ("V1","V3"),
    ("V1","V4"), ("V2","V3"),
    ("V2","V5"),
    ("V3","V4"), ("V4","V5"),
    ("V5","V3"),
    ("V5","V6"), ("V4","V6")
]

G2.add_edges_from(edges_b)

pos_G2 = {
    "V1": (0, 2),
    "V2": (2, 2),
    "V3": (1, 1),
    "V4": (0, 0),
    "V5": (2, 0),
    "V6": (1, -1)
}

nx.draw_networkx(G2, pos_G2, ax=axes[1, 0],
                 node_size=1000, node_color="white", edgecolors="black")
axes[1, 0].set_title("Original Graph 2")
axes[1, 0].axis("off")

cycle2 = traveling_salesman_problem(G2, cycle=True)

print("\nGraph 2 Hamiltonian Circuit:")
print(" -> ".join(cycle2))

nx.draw_networkx(G2, pos_G2, ax=axes[1, 1],
                 node_size=1000, node_color="white", edgecolors="black")

cycle_edges2 = list(zip(cycle2, cycle2[1:]))

nx.draw_networkx_edges(G2, pos_G2, edgelist=cycle_edges2,
                       edge_color="red", width=3, ax=axes[1, 1])

axes[1, 1].set_title("Hamiltonian Cycle - Graph 2")
axes[1, 1].axis("off")

plt.tight_layout()
plt.show()