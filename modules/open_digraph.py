#!../.venv/bin/python3

from typing import List, Dict, Generator
# from type_enforced import Enforcer
# @Enforcer
from mpl_toolkits.mplot3d import Axes3D

import random
import matplotlib.pyplot as plt

class node:
    id: int
    label: str
    parents: Dict[int, int]
    children: Dict[int, int]

    def __init__(self, identity: int, label: str, parents: Dict[int, int] = {}, children: Dict[int, int] = {}):
        """identity: unique id in the graph
        label: string;
        parents: maps a parent nodes id to its multiplicity
        children: maps a child nodes id to its multiplicity """
        self.id = int(identity)
        self.label = str(label)
        self.parents = parents.copy()
        self.children = children.copy()

    def __str__(self):
        return f"Node ID: {self.id}, Label: {self.label}, Parents: {self.parents}, Children: {self.children}"


class open_digraph:  # for open directed graph
    inputs: List[int]
    outputs: List[int]
    
    nodes: Dict[int, node]
    """Nodes in the graph"""
        
    def __init__(self, inputs: List[int], outputs: List[int], nodes: Generator[node, None, None]):
        """inputs: int list; the ids of the input nodes
        outputs: int list; the ids of the output nodes
        nodes: node iter; """
        self.inputs = inputs
        self.outputs = outputs
        # self.nodes: <int,node> dict
        self.nodes = {node.id: node for node in nodes}

    def __str__(self):
        input_str = f"Inputs: {self.inputs}"
        output_str = f"Outputs: {self.outputs}"
        nodes_str = "\n".join([str(node) for node in self.nodes.values()])
        return f"{input_str}\n{output_str}\nNodes:\n{nodes_str}"

# if __name__ == '__main__':  # the following code is called only when precisely this file is run

import math

def generate_optimized_list(a, b):
    integer_list = list(range(a, b + 1))
    integer_list.sort(reverse=True)
    result_list = []
    ascending = True
    while integer_list:
        result_list.append(integer_list.pop(0)) if ascending else result_list.append(integer_list.pop())
        ascending = not ascending
    return result_list


def generate_polygon_coordinates_3d(n, radius=1):
    theta_values = [2 * math.pi * i / n for i in range(n)]
    x_values = [radius * math.cos(theta) for theta in theta_values]
    y_values = [radius * math.sin(theta) for theta in theta_values]
    z_values = generate_optimized_list(1,n)
    return (x_values, y_values, z_values)


def rand_3d_coord(n: int) -> List[tuple]:
    x = list(range(n))
    y = list(range(n))
    z = list(range(n))
    random.shuffle(x)
    random.shuffle(y)
    random.shuffle(z)
    return x, y, z
    
def rand_graph(n: int) -> open_digraph:
    nodes = [node(identity=i, label=f"{i}") for i in range(0, n)]
    for src in nodes:
        nb_links = random.randint(1,3)
        targets = random.sample([node for node in nodes if node != src], min(nb_links, n - 1))
        for dst in targets:
            src.children[dst.id] = 1
            # dst.parents[src.id] = 1
    return open_digraph([], [], nodes)

N = 10
graph = rand_graph(N)
print(graph)
x,y,z = generate_polygon_coordinates_3d(N, N+1)
point_assoc = {n: c for c, n in zip(zip(x,y,z), graph.nodes.values())}

fig = plt.figure()
plt.subplots_adjust(left=0, right=1, bottom=0, top=1)
ax = fig.add_subplot(111, projection='3d')
ax.set_xlim(-(N+3),N+3)
ax.set_ylim(-(N+3),N+3)
ax.scatter(x,y,z, linewidths=2)
for i, label in enumerate(graph.nodes.values()):
    x,y,z = point_assoc[label]
    ax.text(x, y, z, str(label.id), color='black')

for src in graph.nodes.values():
    print (point_assoc[src])
    srcx,srcy,srcz = point_assoc[src]
    for dst in src.children.keys():
        dst = graph.nodes[dst]
        dstx,dsty,dstz = point_assoc[dst]
        ax.plot([srcx, dstx], [srcy, dsty], [srcz, dstz], linewidth=2)
        #ax.quiver(srcx, srcy, srcz, dstx, dsty, dstz)

plt.show()





