#! ./.venv/bin/python3

import sys
import os

    
from modules.boolean_circuit import bool_circ
import modules.graph_checker
import modules.graphviz_writter
import modules.matrix
from modules.node_class import node
from modules.open_digraph import open_digraph


g = open_digraph.empty()
# g = bool_circ.empty()
i0 = g.add_node("x0")
g.add_input_id(i0)
i1 = g.add_node("x1")
g.add_input_id(i1)
i2 = g.add_node("x2")
g.add_input_id(i2)
cp1 = g.add_node("")
g += g[i0:cp1]
cp2 = g.add_node("")
g += g[i1:cp2]
div1 = g.add_node(node.OR)
g += [cp1,i2], div1
div2 = g.add_node(node.OR)
g += [cp1,cp2], div2
and1 = g.add_node(node.AND)
g += [div1,cp2], and1
not1 = g.add_node(node.NOT)
g += and1, not1
and2 = g.add_node(node.AND)
g += [not1, div2], and2
not2 = g.add_node(node.NOT)
g += and2, not2
g.add_output_id(not2)
print(g)
g.save_as_dot_file("test.dot")
#g : od.bool_circ = od.bool_circ.from_dot_file("test.dot")
print(g)
# g.display(url=False)
g = open_digraph.from_dot_file("test.dot")
print("finito")
