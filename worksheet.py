#! ./.venv/bin/python3

import sys
import os
if True:  # for not moving during formatting
    root = os.path.normpath(os.path.join("__file__", "."))
    sys.path.append(root)
    from modules import open_digraph as od

import inspect

nodein = od.node(0, "in", {}, {1: 1})
node1 = od.node(1, "uno", {4: 4}, {2: 2})
node2 = od.node(2, "dos", {1: 1}, {3: 3})
node3 = od.node(3, "tre", {2: 2}, {4: 4, 5: 1})
node4 = od.node(4, "quadro", {3: 3}, {1: 1})
nodeout = od.node(5, "out", {}, {})
inputs = [0, 4]
outputs = [5, 3]
nodes = [nodein, node1, node2, node3, node4, nodeout]
g = od.open_digraph(inputs.copy(), outputs.copy(), nodes)
# g.save_as_dot_file("dos.dot", verbose=False)
# g.display()
g2 = g.from_dot_file("dos.dot")
print(g2)
g.display()
print("finito")
