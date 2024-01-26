from typing import List, Dict, Generator
# from type_enforced import Enforcer
# @Enforcer


class node:
    id: int
    label: str
    parents: Dict[int, int]
    children: Dict[int, int]

    def __init__(self, identity: int, label: str, parents: Dict[int, int], children: Dict[int, int]):
        """identity: unique id in the graph
        label: string;
        parents: maps a parent nodes id to its multiplicity
        children: maps a child nodes id to its multiplicity """
        self.id = int(identity)
        self.label = str(label)
        self.parents = parents
        self.children = children

    def __str__(self):
        return f"Node ID: {self.id}, Label: {self.label}, Parents: {self.parents}, Children: {self.children}"

    def __repr__(self) -> str:
        return repr(str(self))

class open_digraph:  # for open directed graph
    inputs: List[int]
    outputs: List[int]
    nodes: Dict[int, node]

    def __init__(self, inputs: List[int], outputs: List[int], nodes: List[node]):
        """inputs: int list; the ids of the input nodes
        outputs: int list; the ids of the output nodes
        nodes: node iter; """
        self.inputs = inputs.copy()
        self.outputs = outputs.copy()
        # self.nodes: <int,node> dict
        self.nodes = {node.id: node for node in nodes}

    def __str__(self):
        input_str = f"Inputs: {self.inputs}"
        output_str = f"Outputs: {self.outputs}"
        nodes_str = "\n".join([str(node) for node in self.nodes.values()])
        return f"{input_str}\n{output_str}\nNodes:\n{nodes_str}"
    
    def __repr__(self) -> str:
        return repr(str(self))
    
    @classmethod
    def empty(cls):
        cls.inputs = []
        cls.outputs = []
        cls.nodes = {}

    def copy(self):
        copyClass = open 
        return