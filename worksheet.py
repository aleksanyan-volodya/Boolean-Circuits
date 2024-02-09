#! ./.venv/bin/python3

from modules import open_digraph as od
import inspect

g = od.open_digraph.rand_one_way_graph(5, max_connected=2, max_weight=2);
print(g)
print()
print(repr(g))

g.into_dot_file("test.dot")

print("finito")
