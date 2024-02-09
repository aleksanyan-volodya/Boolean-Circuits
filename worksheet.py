#! ./.venv/bin/python3

import sys
import os
if True:  # for not moving during formatting
    root = os.path.normpath(os.path.join("__file__", "."))
    sys.path.append(root)
    from modules import open_digraph as od

import inspect

g = od.open_digraph.rand_one_way_graph(5, max_connected=2, max_weight=25);
print(g)
print()
print(repr(g))

g.into_dot_file("test.dot")

print("finito")
