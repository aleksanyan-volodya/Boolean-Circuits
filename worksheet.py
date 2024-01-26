from modules import open_digraph as od
import inspect

node1 = od.node(identity=1, label="Node 1", parents={}, children={})
node2 = od.node(identity=2, label="Node 2", parents={}, children={})
node3 = od.node(identity=3, label="Node 3", parents={}, children={})

graph_nodes = [node1, node2, node3]
graph_inputs = [1]
graph_outputs = [3]

my_graph = od.open_digraph(graph_inputs, graph_outputs, graph_nodes)

print(my_graph)
