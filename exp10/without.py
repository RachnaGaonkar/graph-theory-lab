import networkx as nx
import matplotlib.pyplot as plt

steps1 = []
steps2 = []

def hamiltonian_circuit(G, steps):

    n = len(G.nodes())
    visited_steps = set()

    def add_step(path):

        if len(steps) > 50:
            return

        tup = tuple(path)
        if tup not in visited_steps:
            visited_steps.add(tup)
            steps.append(path.copy())

    def solve(path):

        add_step(path)

        if len(path) == n:
            if G.has_edge(path[-1], path[0]):
                final_path = path + [path[0]]
                add_step(final_path)
                return final_path
            return None

        for neighbor in sorted(G.neighbors(path[-1])):

            if neighbor not in path:

                path.append(neighbor)
                result = solve(path)

                if result:
                    return result

                path.pop()

        return None

    for start in G.nodes():
        result = solve([start])
        if result:
            return result

    return None

G1 = nx.Graph()

edges1 = [
    ("V1","V2"), ("V2","V3"),
    ("V3","V4"), ("V4","V1"),
    ("V1","V5"), ("V2","V5"),
    ("V3","V5"), ("V4","V5")
]

G1.add_edges_from(edges1)

pos1 = {
    "V1": (0, 1),
    "V2": (1, 2),
    "V3": (2, 1),
    "V4": (1, 0),
    "V5": (1, 1)
}

cycle1 = hamiltonian_circuit(G1, steps1)

print("Graph 1 Hamiltonian Circuit:")
print(" -> ".join(cycle1))

cols = 2
rows = (len(steps1) + cols - 1) // cols

fig1, axes1 = plt.subplots(rows, cols, figsize=(14, rows * 4))
axes1 = axes1.flatten()

for i, step in enumerate(steps1):

    ax = axes1[i]

    nx.draw_networkx(G1, pos1,
                     node_size=900,
                     node_color="white",
                     edgecolors="black",
                     ax=ax)

    step_edges = list(zip(step, step[1:]))

    nx.draw_networkx_edges(G1, pos1,
                           edgelist=step_edges,
                           edge_color="red",
                           width=3,
                           ax=ax)

    ax.set_title(f"Step {i+1}: {' -> '.join(step)}")
    ax.axis("off")

for j in range(len(steps1), len(axes1)):
    axes1[j].axis("off")

plt.tight_layout()
plt.show()

G2 = nx.Graph()

edges2 = [
    ("V1","V2"), ("V1","V3"),
    ("V1","V4"), ("V2","V3"),
    ("V2","V5"),
    ("V3","V4"), ("V4","V5"),
    ("V5","V3"),
    ("V5","V6"), ("V4","V6")
]

G2.add_edges_from(edges2)

pos2 = {
    "V1": (0, 2),
    "V2": (2, 2),
    "V3": (1, 1),
    "V4": (0, 0),
    "V5": (2, 0),
    "V6": (1, -1)
}

cycle2 = hamiltonian_circuit(G2, steps2)

print("\nGraph 2 Hamiltonian Circuit:")
print(" -> ".join(cycle2))

cols = 2
rows = (len(steps2) + cols - 1) // cols

fig2, axes2 = plt.subplots(rows, cols, figsize=(14, rows * 4))
axes2 = axes2.flatten()

for i, step in enumerate(steps2):

    ax = axes2[i]

    nx.draw_networkx(G2, pos2,
                     node_size=900,
                     node_color="white",
                     edgecolors="black",
                     ax=ax)

    step_edges = list(zip(step, step[1:]))

    nx.draw_networkx_edges(G2, pos2,
                           edgelist=step_edges,
                           edge_color="red",
                           width=3,
                           ax=ax)

    ax.set_title(f"Step {i+1}: {' -> '.join(step)}")
    ax.axis("off")

for j in range(len(steps2), len(axes2)):
    axes2[j].axis("off")

plt.tight_layout()
plt.show()