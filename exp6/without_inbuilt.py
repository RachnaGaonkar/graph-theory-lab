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

G = nx.Graph()
for i in range(n):
    for j in range(i+1, n):
        if matrix[i][j] != 0:
            G.add_edge(labels[i], labels[j], weight=matrix[i][j])

edges = []
for i in range(n):
    for j in range(i+1, n):
        if matrix[i][j] != 0:
            edges.append((matrix[i][j], labels[i], labels[j]))

edges.sort()

components = [{label} for label in labels]

mst_edges = []
steps = []

for w, u, v in edges:
    
    u_comp = None
    v_comp = None
    
    for comp in components:
        if u in comp:
            u_comp = comp
        if v in comp:
            v_comp = comp

    if u_comp != v_comp:
        mst_edges.append((u, v, w))
        steps.append((list(mst_edges), (u, v)))
        
        new_comp = u_comp.union(v_comp)
        components.remove(u_comp)
        components.remove(v_comp)
        components.append(new_comp)

pos = {
    'A': (0, 1),
    'B': (1, 1.5),
    'C': (2, 1),
    'D': (2, 0),
    'E': (1, -0.5),
    'F': (0, 0)
}

plt.figure(figsize=(16,10))

plt.subplot(2, 3, 1)
nx.draw(G, pos, with_labels=True, node_size=1000, node_color='lightblue')
edge_labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
plt.title("Original Graph")

for i, (step_edges, new_edge) in enumerate(steps):
    mst_step = nx.Graph()
    mst_step.add_nodes_from(labels)
    mst_step.add_weighted_edges_from(step_edges)
    
    plt.subplot(2, 3, i+2)

    nx.draw(mst_step, pos, with_labels=True, node_size=1000, edge_color='black')
    
    nx.draw_networkx_edges(
        mst_step, pos,
        edgelist=[new_edge],
        edge_color='red',
        width=3
    )
    
    edge_labels = nx.get_edge_attributes(mst_step, 'weight')
    nx.draw_networkx_edge_labels(mst_step, pos, edge_labels=edge_labels)
    
    plt.title(f"Step {i+1}")

plt.tight_layout()
plt.show()

print("MST Edges:", mst_edges)