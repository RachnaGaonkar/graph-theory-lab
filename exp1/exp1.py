 
import networkx as nx
import matplotlib.pyplot as plt 


G_null = nx.empty_graph(5) 


G_complete = nx.complete_graph(6)

G_path = nx.path_graph(5)

G_bipartite = nx.complete_bipartite_graph(3, 4)

G_cycle = nx.cycle_graph(8)


G_wheel = nx.wheel_graph(6)

pos_null = nx.spring_layout(G_null)
pos_complete = nx.spring_layout(G_complete)
pos_path = {0:(0,0),1:(1,0),2:(2,0),3:(3,0),4:(4,0)}
pos_bipartite = nx.bipartite_layout(G_bipartite, nodes=range(3))
pos_cycle =nx.circular_layout(G_cycle)
pos_wheel = {5:(-0.689,-0.020),1:(0.707,-0.020),2:(0.707,0.707),3:(0,1),4:(-0.707,0.707),0:(-0.012,0.453)}

plt.figure(figsize=(12, 8))

plt.subplot(231)
nx.draw(G_null, pos_null, with_labels=True, node_color='lightblue', edge_color='gray')
plt.title("Null Graph N5")

plt.subplot(232)
nx.draw(G_complete,pos_complete, with_labels=True, node_color='lightgreen', edge_color='gray')
plt.title("Complete Graph K6")

plt.subplot(233)
nx.draw(G_path,pos_path, with_labels=True, node_color='lightcoral', edge_color='gray')
plt.title("Path Graph P5")      

plt.subplot(234)
nx.draw(G_bipartite,pos_bipartite, with_labels=True, node_color='lightyellow', edge_color='gray')
plt.title("Bipartite Graph K3,4")

plt.subplot(235)
nx.draw(G_cycle,pos_cycle, with_labels=True, node_color='lightpink', edge_color='gray')
plt.title("Cycle Graph C8")

plt.subplot(236)
nx.draw(G_wheel,pos_wheel, with_labels=True, node_color='lightcyan', edge_color='gray')
plt.title("Wheel Graph W6")
plt.tight_layout()
plt.show()




