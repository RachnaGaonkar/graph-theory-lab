import networkx as nx
import matplotlib.pyplot as plt

fig, axes = plt.subplots(2, 2, figsize=(12, 10))

G_final = nx.Graph()
G_final.add_edges_from([
    (1,2),(1,3),
    (4,5),(4,6),
    (2,3),
    (5,6)
])

pos = nx.circular_layout(G_final)


G1 = nx.Graph()
G1.add_edge(1, 2)
G1.add_edge(1, 3)
nx.draw(G1, pos, ax=axes[0, 0], with_labels=True,
        node_color='lightblue', node_size=800)
axes[0, 0].set_title("Step 1\nDeg: [2,2,2,2,2,2] → [1,1,2,2,2]")


G2 = nx.Graph()
G2.add_edges_from(G1.edges())
G2.add_edge(4, 5)
G2.add_edge(4, 6)
nx.draw(G2, pos, ax=axes[0, 1], with_labels=True,
        node_color='lightgreen', node_size=800)
axes[0, 1].set_title("Step 2\nDeg: [2,2,2,1,1] → [1,1,1,1]")


G3 = nx.Graph()
G3.add_edges_from(G2.edges())
G3.add_edge(2, 3)
nx.draw(G3, pos, ax=axes[1, 0], with_labels=True,
        node_color='orange', node_size=800)
axes[1, 0].set_title("Step 3\nDeg: [1,1,1,1] → [1,1,0]")


G4 = nx.Graph()
G4.add_edges_from(G3.edges())
G4.add_edge(5, 6)
nx.draw(G4, pos, ax=axes[1, 1], with_labels=True,
        node_color='pink', node_size=800)
axes[1, 1].set_title("Final\nDeg: [1,1,0] → [0,0,0]")

plt.tight_layout()
plt.show()