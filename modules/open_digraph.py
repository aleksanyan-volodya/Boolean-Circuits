#!../.venv/bin/python3

from typing import List, Dict, Generator
import random
import logging as log

class node:
    __id: int
    __label: str
    __parents: Dict[int, int]
    __children: Dict[int, int]

    def __init__(self, identity: int, label: str, parents: Dict[int, int], children: Dict[int, int]):
        """
        identity: unique id in the graph
        label: string;
        parents: maps a parent nodes id to its multiplicity
        children: maps a child nodes id to its multiplicity 
        """
        self.__id = int(identity)
        self.__label = str(label)
        self.__parents = parents.copy()
        self.__children = children.copy()
        
    @classmethod
    def _default(cls):
        res = cls(0, "", {}, {})
        res.__id = None
        res.__label = None
        res.__children = None
        res.__parents = None
        return res

    def get_info(self):
        """
        i, l, p, c = self.get_info()
        """
        return self.get_id(), self.get_label(), self.get_parents(), self.get_children()

    def __str__(self):
        i, l, p, c = self.get_info()
        return f"Node ID: {i} (Labeled \"{l}\")\nParents: {p}, Children: {c}"

    def __repr__(self) -> str:
        t = " "*4
        i, l, p, c = self.get_info()
        return f"Node{{{t}id: {i}\n{t}label: \"{l}\"\n{t}parents: {p}\n{t}children: {c}"
    
    def __eq__(self, other):
        if not isinstance(other, node):
            return False
        return (
            self.__id == other.__id and
            self.__label == other.__label and
            self.__parents == other.__parents and
            self.__children == other.__children
        )


    def copy(self):
        """
        make a copy of the node
        """
        i, l, p, c = self.get_info()
        copyClass = node(i, l, p, c)
        return copyClass

    # Getters
    def get_id(self):
        return self.__id

    def get_label(self):
        return self.__label

    def get_parents(self):
        return self.__parents

    def get_children(self):
        return self.__children

    # Setters
    def set_id(self, id):
        self.__id = id
        return self

    def set_label(self, label):
        self.__label = label
        return self

    def set_parents(self, parents):
        self.__parents = parents
        return self

    def set_children(self, children):
        self.__children = children
        return self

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
    def remove_parent_once(self, parent_id):
        """
        Remove a multipilicity of @parent_id node
        @parent_id : the id of the parent 

        @raise KeyError - if the id doesnt exist
        """
        id = int(parent_id)

        if (not id in self.__parents):
            s = f"The node {self.get_label()} (id: {self.get_id()}) doesn't have a parent with id {id}\n{self.__str__()}"
            # log.exception(s)
            raise KeyError(s)

        if self.__parents[id] <= 1:
            del self.__parents[id]
        else:
            self.__parents[id] -= 1

    def remove_child_once(self, child_id):
        """
        Remove a multipilicity of @child_id node
        @child_id : the id of the child 

        @raise KeyError - if the id doesnt exist
        """
        id = int(child_id)
        if (not id in self.parents):
            s = f"The node {self.get_label()} (id: {self.get_id()}) doesn't have a child with id {id}\n{self.__str__()}"
            log.exception(s)
            raise KeyError(s)
        if self.__children[child_id] <= 1:
            del self.__children[child_id]
        else:
            self.__children[child_id] -= 1

    def remove_parent_id(self, parent_id):
        """
        Remove the @parent_id node 
        @parent_id : the id of the parent 

        @raise KeyError - if the id doesnt exist
        """
        id = int(parent_id)
        if (not id in self.__parents):
            s = f"The node {self.get_label()} (id: {self.get_id()}) doesn't have a parent with id {id}\n{self.__str__()}"
            log.exception(s)
            raise KeyError(s)
        del self.__parents[parent_id]

    def remove_child_id(self, child_id):
        """
        Remove the @child_id node 
        @child_id : the id of the child 

        @raise KeyError - if the id doesnt exist
        """
        id = int(child_id)
        if (not id in self.__children):
            s = f"The node {self.get_label()} (id: {self.get_id()}) doesn't have a child with id {id}\n{self.__str__()}"
            log.exception(s)
            raise KeyError(s)
        del self.__children[child_id]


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
        return cls([], [], {})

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
        """

        """
        return self.inputs

    def get_output_ids(self):
        """

        """
        return self.outputs

    def get_id_node_map(self):
        """

        """
        return self.nodes

    def get_nodes(self):
        """

        """
        return self.nodes.values()

    def get_node_ids(self):
        return self.nodes.keys()

    def get_node_by_id(self, id: int):
        """
        @raise IndexError si pas trouvé 
        """
        if (not id in self.nodes):
            # log.debug(f"error while get_node_by_id(g,{id})")
            s = f"The node with id: {self.get_id()} was not found in graph :\n{self.__str__()}"
            log.exception(s)
            raise IndexError(s)
        return self.nodes[id]

    def get_nodes_by_ids(self, id_list):
        """
        @raise IndexError if one of them is not found 
        """
        return list(self.nodesget_node_by_id(id) for id in id_list)

    # Setters

    def set_inputs(self, inputs_):
        self.inputs = inputs_
        return self

    def set_outputs(self, outputs_):
        self.outputs = outputs_
        return self

    # Adding elements in the graph

    def add_edge(self, src: int, tgt: int):
        """
        @src : parent ID 
        @tgt : child ID 

        @raise KeyError - if one of the two IDs doesnt exist in the graph
        """
        # f"An error has occured while add_edge(g,{src},{tgt}) :\n{e}"
        src, tgt = int(src), int(tgt)
        if (not src in self.nodes):
            s = f"The node with id: {src} isn't in the graph\n{self.__str__()}"
            log.exception(s)
            raise KeyError(s)
        if (not tgt in self.nodes):
            s = f"The node with id: {src} isn't in the graph\n{self.__str__()}"
            log.exception(s)
            raise KeyError(s)

        self.nodes[src].add_child_id(tgt)
        self.nodes[tgt].add_parent_id(src)

    def add_edges(self, edges):
        """
        @edges : parent_node*child_node list

        @raise KeyError - if an ID isn't in the graph
        """
        for src, tgt in edges:
            self.add_edge(src, tgt)

    def add_node(self, label="", parents=None, children=None):
        """
        label : label of the new node
        parents : maps a parent of the new node to its multiplicity
        children: maps a child of the new node to its multiplicity
        IMPORTANT : 
            This method won't add the new node as an input or an output,
            other methods will be used to add inputs/outputs
        returns the new node's id

        @raise KeyError - if an ID isn't in the graph
        """

        parents = {} if parents is None else parents
        children = {} if parents is None else parents

        new_id = self.new_id()
        # N = node(new_id, label, parents, children)
        # self.nodes[new_id]=N
        self.get_node_by_id(new_id).add_child_id(new_id)

        try:
            for par, mul in parents.items():
                (self.add_edge(par, new_id) for _ in range(mul))
            for chi, mul in children.items():
                (self.add_edge(new_id, chi) for _ in range(mul))
        except KeyError as k:
            s = f"error while adding the node {node(new_id,label,parents,children)}"
            k.add_note(s)
            raise k

        return new_id

    def add_input_id(self, input_id: int):
        """
        Adds a new input id in the graph
        """
        self.inputs.append(input_id)

    def add_output_id(self, output_id: int):
        """
        Adds a new output id in the graph
        """
        self.outputs.append(output_id)

    # Remove elements from the graph

    def remove_edge(self, src: int, tgt: int):
        """
        Removes one edge connecting node at id @src with @tgt
        @src : The id of the source node
        @tgt : The id of the target node

        @raise KeyError - if an id isnt in the graph
        """
        try:
            self.get_node_by_id(src).remove_child_once(tgt)
            self.get_node_by_id(tgt).remove_parent_once(src)
        except KeyError as k:
            s = f"error while remove_edge(g, src : {src}, tgt : {tgt})"
            k.add_note(s)
            raise k
        return self

    def remove_edges(self, src_tgt_list):
        """
        removes one edge (one multiplicity) of multiple couples of 
        parents * children
        @src_tgt_list : list of ID pairs parent*child to remove a connection

        @raise KeyError - if an id isnt in the graph
        """
        try:
            for src, tgt in src_tgt_list:
                self.remove_edge(src, tgt)
        except KeyError as k:
            s = f"error while remove_edges(g, list : {src_tgt_list})"
            k.add_note(s)
            raise k
        return self

    def remove_parallel_edges(self, src: int, tgt: int):
        """
        Removes all the edges connecting node at id @src with @tgt
        @src : The id of the source node
        @tgt : The id of the target node
        """
        try:
            self.get_node_by_id(src).remove_child_id(tgt)
            self.get_node_by_id(tgt).remove_parent_id(src)
        except KeyError as k:
            s = f"error while remove_parallel_edges(g, src : {src}, tgt : {tgt})"
            k.add_note(s)
            raise k
        return self

    def remove_several_parallel_edges(self, src_tgt_list):
        """
        Removes all the edges between multiple pairs of src*tgt
        @src_tgt_list :  list of ID pairs to remove all the edges from
        """
        try:
            for src, tgt in src_tgt_list:
                self.remove_parallel_edges(src, tgt)
        except KeyError as k:
            s = f"error while remove_edges(g, list : {src_tgt_list})"
            k.add_note(s)
            raise k

    def remove_node_by_id(self, id_: int):
        """
        Removes the node at id @id_ with all the edges connected to it
        @id_ : The id of the node to be removed
        """
        # bro wtf
        self.remove_edges(
            [(id_, chi) for chi in self.get_node_by_id(id_).get_children().keys()])
        self.remove_edges(
            [(par, id_) for par in self.get_node_by_id(id_).get_parents().keys()])
        self.remove_node_by_id(id_)

    def remove_nodes_by_id(self, id_list):
        for id_ in id_list:
            self.remove_node_by_id(id_)

    def is_well_formed(self):
        """
        Returns True if the Graph respects the all the criterias
        """
        # Test case 1 : inputs
        for id_ in self.get_input_ids():
            if not (id_ in self):
                return False

            node_ = self.get_node_by_id(id_)
            if node_.get_parents() != {} or len(node_.get_children()) != 1:
                return False

            for unique in node_.get_children().values():
                if unique != 1:
                    return False

        # Test case 2 : outputs
        for id_ in self.get_output_ids():
            if not (id_ in self.get_nodes()):
                return False
            node_ = self.get_node_by_id(id_)
            if node_.get_children() != {} or len(node_.get_parents()) != 1:
                return False
            for unique in node_.get_parents.values():
                if unique != 1:
                    return False

        for key, node in self.get_nodes().items():
            if key != node.get_id():
                return False
            for chi_id, chi_mul in node.get_children().items():
                chi_node = self.get_nodes()[chi_id]
                if chi_node.get_parents()[key] != chi_mul:
                    return False
            for par_id, par_mul in node.get_parents().items():
                par_node = self.get_nodes()[par_id]
                if par_node.get_children()[key] != par_mul:
                    return False
        return True

    # Creating graph with ...

    @classmethod
    def rand_one_way_graph(cls, n: int, n_starting_node: int = 3, n_same_link: int = 3):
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
