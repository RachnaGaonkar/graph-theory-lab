import networkx as nx
import matplotlib.pyplot as plt
import math

G = nx.Graph()
edges = [
    ("V1","V2"), ("V1","V3"),
    ("V2","V4"), ("V2","V3"),
    ("V3","V4"), ("V4","V5"),
    ("V1","V5"), ("V5","V3"),
    ("V5","V6"), ("V4","V6"),
    ("V1","V7"), ("V7","V2")
]
G.add_edges_from(edges)

def is_connected(G):
    start = list(G.nodes())[0]

    visited = set()
    stack = [start]

    while stack:
        node = stack.pop()

        if node not in visited:
            visited.add(node)

            for nbr in G[node]:
                stack.append(nbr)

    return len(visited) == len(G.nodes())

def count_odd_vertices(G):
    odd = 0
    for node in G.nodes():
        degree = len(G[node])

        if degree % 2 != 0:
            odd += 1

    return odd
def has_eulerian_circuit(G):

    if not is_connected(G):
        return False

    odd = count_odd_vertices(G)

    if odd == 0:
        return True

    return False

def find_euler_circuit(G):

    graph = G.copy()
    start = list(graph.nodes())[0]
    stack = [start]
    circuit = []

    while stack:
        current = stack[-1]
        if len(graph[current]) > 0:
            next_node = list(graph[current])[0]
            stack.append(next_node)
            graph.remove_edge(current, next_node)

        else:

            circuit.append(stack.pop())

    return circuit[::-1]

if has_eulerian_circuit(G):

    print("Eulerian Circuit EXISTS ")
    path = find_euler_circuit(G)
    print("\nEulerian Circuit:\n")
    for i in range(len(path)-1):
        print(path[i], "->", path[i+1])

    pos = {
        "V1": (0,2),
        "V2": (2,2),
        "V3": (1,1),
        "V4": (2,0),
        "V5": (0,0),
        "V6": (1,-1),
        "V7": (1,3)
    }

    tempG = G.copy()

    total_steps = len(path) - 1

    cols = 3
    rows = math.ceil(total_steps / cols)

    plt.figure(figsize=(10, rows * 5))

    for step in range(total_steps):

        u = path[step]
        v = path[step + 1]

        plt.subplot(rows, cols, step + 1)

        nx.draw(tempG,pos,with_labels=True,font_size=10,node_size=500,width=2)

        nx.draw_networkx_edges(tempG,pos,edgelist=[(u,v)],width=5)

        plt.title(f"Step {step+1}\nVisit {u}-{v}")

        tempG.remove_edge(u, v)

    plt.tight_layout()
    plt.show()
else:
    print("Eulerian Circuit DOES NOT Exist ")