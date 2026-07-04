import networkx as nx
import matplotlib.pyplot as plt

G1 = nx.Graph()

edges_a = [
    ("V1","V2"), ("V2","V3"),
    ("V3","V4"), ("V4","V1"),
    ("V1","V5"), ("V2","V5"),
    ("V3","V5"), ("V4","V5")
]

G1.add_edges_from(edges_a)
G2 = nx.Graph()

edges_b = [
    ("V1","V2"), ("V1","V3"),
    ("V2","V4"), ("V2","V3"),
    ("V3","V4"), ("V4","V5"),
    ("V1","V5"), ("V5","V3"),
    ("V5","V6"), ("V4","V6"),
   
]

G2.add_edges_from(edges_b)

def check_euler(G, name):
    print(name)

    if nx.is_eulerian(G):

        print("Eulerian Circuit EXISTS ")

        circuit = list(nx.eulerian_circuit(G))

        path = [circuit[0][0]]

        for u, v in circuit:
            path.append(v)

        print("\nEulerian Circuit Path:")
        print(" -> ".join(path))

    elif nx.has_eulerian_path(G):

        print("Eulerian Trail EXISTS (not circuit) ")

        trail = list(nx.eulerian_path(G))

        path = [trail[0][0]]

        for u, v in trail:
            path.append(v)

        print("\nEulerian Trail Path:")
        print(" -> ".join(path))

    else:

        print("Neither Eulerian Trail nor Circuit ❌")
def draw_graph(G, title, pos_id):

    pos = nx.spring_layout(G, seed=42)

    plt.subplot(pos_id)

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_size=1000,
        width=2
    )

    plt.title(title)

check_euler(G1, "GRAPH (a)")
check_euler(G2, "GRAPH (b)")

plt.figure(figsize=(12,5))

draw_graph(G1, "Graph (a)", 121)
draw_graph(G2, "Graph (b)", 122)

plt.show()