import networkx as nx
import matplotlib.pyplot as plt

G1 = nx.Graph()

G1_edges = [
('A','B'),('B','F'),('B','H'),('F','H'),('H','I'),
('I','C'),('C','A'),
('C','G'),('C','D'),('G','D'),('D','A'),
('G','E'),('D','E'),
('E','F'),('G','I')
]

for u,v in G1_edges:
    G1.add_edge(u,v)

pos1 = {
'A':(1.18,3.8),'B':(3.7,3.4),'F':(2.6,2),
'H':(3,0),'I':(1,0),'C':(0,2),
'G':(1.01,1.734),'D':(1,2.5),'E':(1.6,2.04)
}

G2 = nx.Graph()

G2_edges = [
(1,2),(2,5),(5,8),(8,9),(1,3),(3,4),
(9,7),(7,4),(4,1),(1,6),(2,6),
(3,2),(3,5),(7,8),(6,9)
]

for u,v in G2_edges:
    G2.add_edge(u,v)

pos2 = {
1:(2,4),2:(4,4),5:(4.101,3.274),8:(4,1.7),
9:(2.7,1.245),7:(1.9,1.5),4:(1.4,3.01),
3:(2.7,3.6),6:(2.7,2.6)
}

def count_nodes(graph):
    return len(graph.nodes())

def count_edges(edge_list):
    return len(edge_list)

def calculate_degree(edge_list):
    degree = {}

    for u,v in edge_list:

        if u not in degree:
            degree[u] = 0
        if v not in degree:
            degree[v] = 0

        degree[u] += 1
        degree[v] += 1

    return degree

def find_cycles(graph):

    visited = set()
    stack = []
    parent = {}
    cycles = []

    def dfs(v,p):
        visited.add(v)
        stack.append(v)

        for neighbor in graph.neighbors(v):

            if neighbor == p:
                continue

            if neighbor not in visited:
                parent[neighbor] = v
                dfs(neighbor,v)

            elif neighbor in stack:
                cycle = []
                idx = stack.index(neighbor)

                for node in stack[idx:]:
                    cycle.append(node)

                if cycle not in cycles:
                    cycles.append(cycle)

        stack.pop()

    for node in graph.nodes():
        if node not in visited:
            dfs(node,None)

    return cycles

print("GRAPH 1")
print("Nodes:",count_nodes(G1))
print("Edges:",count_edges(G1_edges))

deg1 = calculate_degree(G1_edges)
print("Degree of nodes:",deg1)

cycles1 = find_cycles(G1)

print("Cycles:")
for c in cycles1:
    print(c)


print("\nGRAPH 2")
print("Nodes:",count_nodes(G2))
print("Edges:",count_edges(G2_edges))

deg2 = calculate_degree(G2_edges)
print("Degree of nodes:",deg2)

cycles2 = find_cycles(G2)

print("Cycles:")
for c in cycles2:
    print(c)


if sorted(deg1.values()) == sorted(deg2.values()) and count_edges(G1_edges)==count_edges(G2_edges):
    print("\nGraphs MAY be isomorphic (degree sequence matches)")
else:
    print("\nGraphs are NOT isomorphic")

plt.figure(figsize=(10,5))

plt.subplot(121)
nx.draw(G1,pos1,with_labels=True,node_color='lightblue',node_size=900)
plt.title("Graph 1")

plt.subplot(122)
nx.draw(G2,pos2,with_labels=True,node_color='lightgreen',node_size=900)
plt.title("Graph 2")

plt.show()