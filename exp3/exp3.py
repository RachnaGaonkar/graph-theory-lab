import networkx as nx
import matplotlib.pyplot as plt

G = nx.Graph()

G.add_nodes_from([1,2,3,4,5,6,7,8])

G.add_edges_from([
    (1,6),(1,5),(1,4),(2,7),(2,6),(2,5),
    (3,8),(3,7),(3,6),(4,8),(4,7),(5,8),
    (1,2),(2,3),(3,4),(4,5),(5,6),
    (6,7),(7,8),(8,1)
])

pos = {
    1:(0,0), 2:(1,0), 3:(1.5,0.5), 8:(-0.5,0.5),
    7:(-0.5,1), 4:(1.5,1), 5:(1,1.5), 6:(0,1.5)
}

plt.figure(figsize=(12,8))

plt.subplot(2,2,1)
nx.draw(G, pos, with_labels=True, node_color="lightblue")
plt.title("Original Graph")

spanning_edges = [(1,2),(2,3),(3,4),(4,5),
                  (5,6),(6,7),(7,8)]

spanning = G.edge_subgraph(spanning_edges)

plt.subplot(2,2,2)
nx.draw(spanning, pos, with_labels=True, node_color="lightgreen")
plt.title("Spanning Subgraph")

selected_nodes = [1,2,5,6]

induced = G.subgraph(selected_nodes)

plt.subplot(2,2,3)
nx.draw(induced, pos, with_labels=True, node_color="orange")
plt.title("Induced Subgraph")

selected_edges = [(1,2),(2,5),(1,6),(6,5)]

edge_induced = G.edge_subgraph(selected_edges)

plt.subplot(2,2,4)
nx.draw(edge_induced, pos, with_labels=True, node_color="pink")
plt.title("Edge-Induced Subgraph")

plt.show()
