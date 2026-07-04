import networkx as nx
import matplotlib.pyplot as plt
import math

G = nx.Graph()

edges = [
    ('0','1','e1'),
    ('0','7','e2'),
    ('7','1','e3'),
    ('1','2','e4'),
    ('7','8','e5'),
    ('7','6','e6'),
    ('2','8','e7'),
    ('6','8','e8'),
    ('6','5','e9'),
    ('2','5','e10'),
    ('2','3','e11'),
    ('5','4','e12'),
    ('3','4','e13')
]

for u, v, label in edges:
    G.add_edge(u, v, label=label)

pos_G = {
    '0': (0, 1.5),
    '1': (0.5, 2),
    '7': (0.5, 0.7),
    '8': (1.4, 1.5),
    '6': (1.4, 0.7),
    '2': (1.4, 2),
    '5': (2, 0.7),
    '3': (2, 2),
    '4': (2.5, 1.5)
}

edge_list = edges
L_nodes = []
L_edges = []
steps = []

for i in range(len(edge_list)):
    u1, v1, label1 = edge_list[i]
    
    L_nodes.append(label1)
    new_edges = []
    
    for j in range(i):
        u2, v2, label2 = edge_list[j]

        if u1 == u2 or u1 == v2 or v1 == u2 or v1 == v2:
            L_edges.append((label1, label2))
            new_edges.append((label1, label2))
    
    steps.append((list(L_nodes), list(L_edges), new_edges))

def circular_layout(nodes, radius=2):
    pos = {}
    n = len(nodes)
    for i, node in enumerate(nodes):
        angle = 2 * math.pi * i / n
        pos[node] = (radius * math.cos(angle), radius * math.sin(angle))
    return pos

cols = 4
rows = math.ceil((len(steps) + 1) / cols)

plt.figure(figsize=(cols*4, rows*3.5))

plt.subplot(rows, cols, 1)
nx.draw(G, pos_G, with_labels=True, node_size=700, node_color='lightblue')
edge_labels = {(u, v): label for u, v, label in edges}
nx.draw_networkx_edge_labels(G, pos_G, edge_labels=edge_labels, font_size=8)
plt.title("Original Graph", fontsize=10)

for i, (nodes, edges_all, new_edges) in enumerate(steps):
    plt.subplot(rows, cols, i+2)
    
    temp = nx.Graph()
    temp.add_nodes_from(nodes)
    temp.add_edges_from(edges_all)
    
    pos_L = circular_layout(nodes)
    
    nx.draw(temp, pos_L, with_labels=True, node_size=600, edge_color='black')
    
    nx.draw_networkx_edges(
        temp, pos_L,
        edgelist=new_edges,
        edge_color='red',
        width=2
    )
    
    plt.title(f"Step {i+1}", fontsize=9)

plt.subplots_adjust(wspace=0.4, hspace=0.6)
plt.show()