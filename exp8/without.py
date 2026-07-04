import networkx as nx
import matplotlib.pyplot as plt
import random

G1 = nx.Graph()
G2 = nx.Graph()

edges_a = [
    ("V1","V2","e1"), ("V2","V3","e2"), ("V3","V4","e3"), ("V4","V1","e4"),
    ("V1","V5","e8"), ("V2","V5","e7"), ("V3","V5","e6"),
    ("V4","V5","e5")
]

edges_b = [
    ("V1","V2","e1"), ("V1","V3","e4"), ("V2","V4","e2"), ("V2","V3","e3"),
    ("V3","V4","e7"), ("V4","V5","e8"),
    ("V1","V5","e5"), ("V5","V3","e6"),
    ("V5","V6","e10"), ("V4","V6","e9")
]

for u,v,e in edges_a:
    G1.add_edge(u, v, label=e)

for u,v,e in edges_b:
    G2.add_edge(u, v, label=e)

def convert(G, path):
    if not path or len(path) < 2:
        return "Empty"

    result = [path[0]]

    for i in range(len(path) - 1):
        u, v = path[i], path[i + 1]

        if G.has_edge(u, v):
            result.append(G[u][v]['label'])
            result.append(v)
        else:
            result.append("❌")
            result.append(v)

    return " -> ".join(result)

def closed_path(G):
    start = list(G.nodes())[0]
    stack = [(start, [start])]

    while stack:
        node, path = stack.pop()

        for nbr in G[node]:
            if not G.has_edge(node, nbr):
                continue

            if nbr == start and len(path) > 2:
                return path + [start]

            if nbr not in path:
                stack.append((nbr, path + [nbr]))

    return [start]

def closed_trail(G):
    start = list(G.nodes())[0]
    stack = [(start, [start], set())]

    while stack:
        node, path, used = stack.pop()

        for nbr in G[node]:
            if not G.has_edge(node, nbr):
                continue

            edge = tuple(sorted((node, nbr)))

            if edge in used:
                continue

            new_used = used | {edge}
            new_path = path + [nbr]

            if nbr == start and len(new_used) > 2:
                return new_path + [start]

            stack.append((nbr, new_path, new_used))

    return [start]

def closed_walk(G, max_steps=20):
    start = list(G.nodes())[0]
    current = start
    path = [start]

    for _ in range(max_steps):
        nbrs = [n for n in G[current] if G.has_edge(current, n)]

        if not nbrs:
            break

        nxt = random.choice(nbrs)
        path.append(nxt)
        current = nxt

        if current == start and len(path) > 3:
            return path

    path.append(start)
    return path

def print_results(G, name):
    print(f"\n{name}")

    cp = closed_path(G)
    print("Closed Path =", convert(G, cp))

    ct = closed_trail(G)
    print("Closed Trail =", convert(G, ct))

    cw = closed_walk(G)
    print("Closed Walk =", convert(G, cw))

def draw_graph(G, title, pos_id):
    pos = nx.spring_layout(G, seed=42)

    plt.subplot(pos_id)
    nx.draw(G, pos, with_labels=True, node_size=700, node_color='lightblue')

    edge_labels = nx.get_edge_attributes(G, 'label')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)

    plt.title(title)

print_results(G1, "GRAPH (a)")
print_results(G2, "GRAPH (b)")

plt.figure(figsize=(12,5))
draw_graph(G1, "Graph (a)", 121)
draw_graph(G2, "Graph (b)", 122)
plt.show()