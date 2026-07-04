import networkx as nx
import matplotlib.pyplot as plt


G_null = nx.Graph()
for i in range(5):
    G_null.add_node(i)


G_complete = nx.Graph()
for i in range(6):
    G_complete.add_node(i)

for i in range(6):
    for j in range(i+1,6):
        G_complete.add_edge(i,j)


G_path = nx.Graph()
for i in range(5):
    G_path.add_node(i)

for i in range(4):
    G_path.add_edge(i,i+1)

G_bipartite = nx.Graph()

set1 = [0,1,2]
set2 = [3,4,5,6]

for n in set1+set2:
    G_bipartite.add_node(n)

for u in set1:
    for v in set2:
        G_bipartite.add_edge(u,v)

# -------- Cycle Graph C8 --------
G_cycle = nx.Graph()

for i in range(8):
    G_cycle.add_node(i)

for i in range(7):
    G_cycle.add_edge(i,i+1)

G_cycle.add_edge(7,0)


G_wheel = nx.Graph()

for i in range(6):
    G_wheel.add_node(i)

outer = [1,2,3,4,5]

for i in range(len(outer)-1):
    G_wheel.add_edge(outer[i],outer[i+1])

G_wheel.add_edge(outer[-1],outer[0])

for i in outer:
    G_wheel.add_edge(0,i)



pos_null = {
0:(1,0),1:(2,1),2:(3,0),3:(1,-1),4:(3,-1)
}

pos_complete = {
0:(0,-1),1:(-1,0),2:(-0.5,-1.5),3:(0.8,0.8),4:(1,-0.5),5:(-0.2,1)
}

pos_path = {
0:(0,0),1:(1,0),2:(2,0),3:(3,0),4:(4,0)
}

pos_bipartite = {
0:(0,0),1:(0,1),2:(0,2),
3:(3,0),4:(3,1),5:(3,2),6:(3,3)
}

pos_cycle = {
0:(1,0),1:(0.7,0.7),2:(0,1),3:(-0.7,0.7),
4:(-1,0),5:(-0.7,-0.7),6:(0,-1),7:(0.7,-0.7)
}

pos_wheel = {
0:(0,0),
1:(1,-1),
2:(1,1),
3:(0,1.5),
4:(-1,1),
5:(-1,-1)
}



plt.figure(figsize=(12,8))

plt.subplot(231)
nx.draw(G_null,pos_null,with_labels=True,node_color='lightblue')
plt.title("Null Graph N5")

plt.subplot(232)
nx.draw(G_complete,pos_complete,with_labels=True,node_color='lightgreen')
plt.title("Complete Graph K6")

plt.subplot(233)
nx.draw(G_path,pos_path,with_labels=True,node_color='lightcoral')
plt.title("Path Graph P5")

plt.subplot(234)
nx.draw(G_bipartite,pos_bipartite,with_labels=True,node_color='lightyellow')
plt.title("Bipartite Graph K3,4")

plt.subplot(235)
nx.draw(G_cycle,pos_cycle,with_labels=True,node_color='lightpink')
plt.title("Cycle Graph C8")

plt.subplot(236)
nx.draw(G_wheel,pos_wheel,with_labels=True,node_color='lightcyan')
plt.title("Wheel Graph W6")

plt.tight_layout()
plt.show()