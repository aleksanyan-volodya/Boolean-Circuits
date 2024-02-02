#!../.venv/bin/python3

from typing import List, Dict, Generator
import random


class node:
    id: int
    label: str
    parents: Dict[int, int]
    children: Dict[int, int]

    def __init__(self, identity: int, label: str, parents: Dict[int, int], children: Dict[int, int]):
        """
        identity: unique id in the graph
        label: string;
        parents: maps a parent nodes id to its multiplicity
        children: maps a child nodes id to its multiplicity 
        """
        self.id = int(identity)
        self.label = str(label)
        self.parents = parents.copy().copy()
        self.children = children.copy().copy()

    def __str__(self):
        return f"Node ID: {self.id}, Label: {self.label}, Parents: {self.parents}, Children: {self.children}"

    def __repr__(self) -> str:
        return repr(str(self))

    def copy(self):
        """
        make a copy of the node
        """
        copyClass = node(self.id, self.label, self.parents, self.children)
        return copyClass
    
    # Getters
    def get_id(self):
        return self.id

    def get_label(self):
        return self.label

    def get_parents(self):
        return self.parents

    def get_children(self):
        return self.children

    # Setters
    def set_id(self, id_):
        self.id = id_

    def set_label(self, label_):
        self.label = label_

    def set_children(self, children_):
        self.children = children_

    # Adding nodes
    def add_parent_id(self, parent_id):
        if parent_id in self.parents.keys():
            self.parents[parent_id] += 1
        else:
            self.parents[parent_id] = 1

    def add_child_id(self, child_id):
        if child_id in self.children.keys():
            self.children[child_id] += 1
        else:
            self.children[child_id] = 1

    # Removing nodes
    def remove_parent_once (self, parent_id):
        """
        Remove a multipilicity of @parent_id node
        @parent_id : the id of the parent 
        """
        try :
            if self.parents[parent_id] <= 1:
                del self.parents[parent_id]
            else:
                self.parents[parent_id] -= 1
        except:
            print(f"The node {self.get_label()} (id: {self.get_id()}) dosn't have a parent with id {parent_id}")

    def remove_child_once (self, child_id):
        """
        Remove a multipilicity of @child_id node
        @child_id : the id of the child 
        """
        try :
            if self.children[child_id] <= 1:
                del self.children[child_id]
            else:
                self.children[child_id] -= 1
        except:
            print(f"The node {self.get_label()} (id: {self.get_id()}) dosn't have a child with id {child_id}")

    def remove_parent_id (self, parent_id):
        """
        Remove the @parent_id node 
        @parent_id : the id of the parent 
        """
        try:
            del self.parents[parent_id]
        except:
            print(f"The node {self.get_label()} (id: {self.get_id()}) dosn't have a parent with id {parent_id}")

    def remove_child_id (self, child_id):
        """
        Remove the @child_id node 
        @child_id : the id of the child 
        """
        try:
            del self.children[child_id]
        except:
            print(f"The node {self.get_label()} (id: {self.get_id()}) dosn't have a child with id {child_id}")



class open_digraph:  # for open directed graph
    inputs: List[int]
    outputs: List[int]

    nodes: Dict[int, node]
    """Nodes in the graph"""

    def __init__(self, inputs: List[int], outputs: List[int], nodes: List[node]):
        """
        inputs: int list; the ids of the input nodes
        outputs: int list; the ids of the output nodes
        nodes: node iter; 
        """
        self.inputs = inputs.copy()
        self.outputs = outputs.copy()
        # self.nodes: <int,node> dict
        self.nodes = {node.id: node.copy() for node in nodes}

    def __str__(self):
        input_str = f"Inputs: {self.inputs}"
        output_str = f"Outputs: {self.outputs}"
        nodes_str = "\n".join([str(node) for node in self.nodes.values()])
        return f"{input_str}\n{output_str}\nNodes:\n{nodes_str}"

    def __repr__(self) -> str:
        return repr(str(self))

    def __contains__(self, id_):
        return id_ in self.nodes


    @classmethod
    def empty(cls):
        """
        Create an empty graph
        """
        cls.inputs = []
        cls.outputs = []
        cls.nodes = {}


    def copy(self):
        """
        Returns a copy of the graph
        """
        copyClass = open_digraph(self.inputs, self.outputs, self.nodes)
        return copyClass


    def new_id(self):
        """
        Returns a new ID that doesn't occure in the graph's nodes
        """
        return max(self.nodes.keys())+1 


    # Getters
    def get_input_ids(self):
        return self.inputs

    def get_output_ids(self):
        return self.outputs

    def get_id_node_map(self):
        return self.nodes

    def get_nodes(self):
        return self.nodes.values()

    def get_node_ids(self):
        return self.nodes.keys()

    def get_node_by_id(self, id):
        return self.nodes[id]

    def get_nodes_by_ids(self, id_list):
        return [self.nodes[id] for id in id_list]


    # Setters
    def set_inputs(self, inputs_):
        self.inputs = inputs_

    def set_outputs(self, outputs_):
        self.outputs = outputs_


    # Adding elements in the graph
    def add_edge(self, src : int, tgt : int):
        """
        @src : parent ID 
        @tgt : child ID 
        if one of the two IDs doesnt exist in the graph, an error will occur !
        """
        self.nodes[src].add_child_id(tgt)
        self.nodes[tgt].add_parent_id(src)
        
    def add_edges(self, edges):
        """
        @edges : parent_node*child_node list
        """
        for par,chi in edges.items():
            self.add_edge(par,chi)

    def add_node(self, label="", parents=None,children=None):
        """
        label : label of the new node
        parents : maps a parent of the new node to its multiplicity
        children: maps a child of the new node to its multiplicity
        IMPORTANT : 
            This method won't add the new node as an input or an output,
            other methods will be used to add inputs/outputs
        returns the new node's id
        """
        N_id = self.new_id()
        N = node(N_id, label, parents, children)
        self.nodes[N_id]=N
        for par,mul in parents.items():
            for _ in range(mul):
                self.add_edge(par,N_id)
        for chi,mul in children.items():
            for _ in range(mul):
                self.add_edge(N_id,chi)
        return N_id
        
    def add_input_id(self, input_id : int):
        """
        Adds a new input id in the graph
        """
        self.inputs.append(input_id)

    def add_output_id(self, output_id : int):
        """
        Adds a new output id in the graph
        """
        self.outputs.append(output_id)


    # Remove elements from the graph
    def remove_edge(self, src : int, tgt : int):
        """
        Removes one edge connecting node at id @src with @tgt
        @src : The id of the source node
        @tgt : The id of the target node
        """
        ...

    def remove_parallel_edges(self, src : int, tgt : int):
        """
        Removes all the edges connecting node at id @src with @tgt
        @src : The id of the source node
        @tgt : The id of the target node
        """
        ...

    def remove_node_by_id(self, id_ : int):
        """
        Removes the node at id @id_ with all the edges connected to it
        @id_ : The id of the node to be removed
        """
        ...


    # Creating graph with ...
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
