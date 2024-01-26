#!../.venv/bin/python3

from typing import List, Dict, Generator
import random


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

    @classmethod
    def rand_one_way_graph(n: int, n_starting_node: int = 3, n_same_link: int = 3):
        nodes = [node(identity=i, label=f"{i}") for i in range(0, n)]
        for src in nodes:
            nb_links = random.randint(1, n_starting_node)
            targets = random.sample(
                [node for node in nodes if node != src], min(nb_links, n - 1))
            for dst in targets:
                src.children[dst.id] = random.randint(1, n_same_link)
                # dst.parents[src.id] = 1
        return open_digraph([], [], nodes)

    @classmethod
    def rand_graph(cls, n: int, n_starting_node: int = 3, n_same_link: int = 2):
        nodes = [node(identity=i, label=f"{i}") for i in range(0, int(n))]
        random.shuffle(nodes)
        for src in nodes:
            nb_links = random.randint(1, n_starting_node)
            targets = random.sample(
                [node for node in nodes if node != src], min(nb_links, n - 1))
            for dst in targets:
                src.children[dst.id] = random.randint(1, n_same_link)
                dst.parents[src.id] = random.choices(list(range(n_same_link)), [
                                                     (n_same_link-x) for x in range(0, n_same_link)])[0]
        return open_digraph([], [], nodes)

    # dot -Tpng -o output.png test.dot
    def into_dot_file(self, filename: str):
        with open(filename, 'w') as fichier:
            fichier.write("digraph {\n")
            for idsrc, src in self.nodes.items():
                for dst, w in src.children.items():
                    for i in range(w):
                        fichier.write(
                            f"{idsrc}:port{i+1} -> {dst}:port{i+1};\n")
            fichier.write("}\n")


# if __name__ == '__main__':  # the following code is called only when precisely this file is run
