import networkx as nx
import matplotlib.pyplot as plt

degree_sequence = list(map(int, input("Enter degree sequence separated by space: ").split()))
n = len(degree_sequence)

G = nx.Graph()
G.add_nodes_from(range(n))

deg_list = [(degree_sequence[i], i) for i in range(n)]

graphs = []
titles = []

step = 1

while True:
    deg_list.sort(key=lambda x: (-x[0], x[1]))
    print(f"\nStep {step}: {deg_list}")

    d, v = deg_list[0]

    if d == 0:
        print("Graph construction complete.")
        break

    deg_list = deg_list[1:]

    if d > len(deg_list):
        print("Invalid degree sequence")
        exit()

    edges_added = []

    for i in range(d):
        deg, u = deg_list[i]

        if deg - 1 < 0:
            print("Invalid degree sequence")
            exit()

        G.add_edge(v, u)
        edges_added.append(f"{v}-{u}")

        deg_list[i] = (deg - 1, u)

    graphs.append(G.copy())
    titles.append(f"Step {step}: {v} → {', '.join(edges_added)}")

    step += 1

final_graph = graphs[-1] if graphs else G
pos = nx.circular_layout(final_graph)  

fig, axes = plt.subplots(2, 2, figsize=(12, 10))
axes = axes.flatten()

for i in range(len(graphs)):
    if i >= 4:  

        nx.draw(graphs[i], pos,
            ax=axes[i],
            with_labels=True,
            node_color='lightgreen',
            node_size=700,
            font_size=10)

    axes[i].set_title(titles[i], fontsize=10)

for i in range(len(graphs), 4):
    axes[i].axis('off')

plt.tight_layout(pad=3.0)
plt.subplots_adjust(hspace=0.5, wspace=0.4, top=0.88)

plt.suptitle("Step-by-Step Graph Construction (Havel-Hakimi)", fontsize=16)

plt.show()