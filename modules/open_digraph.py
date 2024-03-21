#!../.venv/bin/python3

import logging as log
import random
# from random import randint, sample, choices
# regex
import re
import subprocess
import tempfile
import urllib.parse
import warnings
import webbrowser
from collections.abc import Iterable
from typing import Callable, Dict, Generator, List, Tuple


from .matrix import random_matrix

warnings.filterwarnings("always", module=__name__)
log.basicConfig(format='%(levelname)s:%(message)s', level=log.WARNING)

# TODO Surcharge d'operateur ?
from .node_class import node

class open_digraph:  # for open directed graph
    # TODO Sets ?
    __inputs: List[int]
    __outputs: List[int]

    __nodes: Dict[int, node]
    """Nodes in the graph"""

    def __init__(self, inputs: List[int], outputs: List[int], nodes: List[node]):
        """
        inputs: int list; the ids of the input nodes
        outputs: int list; the ids of the output nodes
        nodes: node iter;
        """
        assert (isinstance(inputs, List))
        assert (isinstance(outputs, List))
        assert (isinstance(nodes, List))

        self.__inputs = inputs.copy()
        self.__outputs = outputs.copy()
        # self.nodes: <int,node> dict
        self.__nodes = {node.get_id(): node.copy() for node in nodes}
        if not self.is_well_formed():
            log.warning("The created graph isnt well formed")

    @classmethod
    def empty(cls): return cls([], [], [])

    def __str__(self) -> str:
        i, o, n = self.get_info()
        t = " "*4
        input_str = f"Inputs: {i}"
        output_str = f"Outputs: {o}"
        nodes_str = f"\n{t}".join([str(node) for node in n.values()])
        return f"{input_str}\n{output_str}\nNodes:\n{t}{nodes_str}"

    # for debugging
    def __repr__(self) -> str:
        t = " "*4
        i, o, n = self.get_info()
        nstr = f"\n{t}".join(map(repr, n.values()))
        return f"open_digraph {{__inputs : {i}; __outputs : {o};__nodes : " + nstr + "}"

    # TODO match case ?
    def __contains__(self, other) -> bool:
        # case of an id
        if isinstance(other, int):
            return other in self.get_node_ids()
        # case of a node
        elif isinstance(other, node):
            return other in self.get_nodes()
        else:
            False

    # strict equality
    def __eq__(self, other) -> bool:
        if not isinstance(other, open_digraph):
            return False
        return (
            set(self.__inputs) == set(other.__inputs) and
            len(set(self.__inputs)) == len(self.__inputs) and
            set(self.__outputs) == set(other.__outputs) and
            len(set(self.__outputs)) == len(self.__outputs) and
            self.__nodes == other.__nodes
        )

    def __getitem__(self, args):
        """
        to call graph[idx] or graph[a:b]
        returns referance.s to node.s

        consider graph[a:] == NodeA, [all nodeds in graph]
        similarly graph[:b] == [all nodeds in graph], NodeB

        attention : graph[a,b] == graph[a:b]

        @raise KeyError if not found
        """
        # TODO Match case ?

        # graph[a:b]
        if isinstance(args, slice):
            # begin, end, step
            b, e, s = args.start, args.stop, args.step
            assert s is None, "the statement graph[a:b:X], is not supported, please use graph[a:b]"
            parent: node | list[node] = self.get_nodes() if b is None else b
            child: node | list[node] = self.get_nodes() if e is None else e
            return parent, child
        # graph[key]
        elif isinstance(args, int):  # only one
            key = int(args)
            return self.get_node_by_id(key)
        # graph[()]
        elif isinstance(args, tuple) and len(args) == 0:
            return self.get_nodes()
        # graph[key1, key2, ..., keyn]
        # same as graph[(key1, ..., keyn)]
        elif isinstance(args, tuple):  # and and len(args) > 0
            # same as list(self.__getitem__(a) for a in args)
            return list(self[a] for a in args)
        else:
            raise TypeError("Expected int, empty tuple,"
                            "tuple or slice (without step) "
                            f"got : {type(args)}"
                            )

    def __setitem__(self, key: int, value: node):
        """
        to allow graph[key] = value
        """
        # self[a:b] = value does make sense
        # TODO or should it ? like an edge setter ?
        if isinstance(key, slice):
            raise TypeError("expected a int key graph[key] = value")
        elif isinstance(value, node):
            self.get_id_node_map()[int(key)] = value
        else:
            raise TypeError("The value must be a node")

    def __edge_modifier_helper(self, other, fsrc_modifier, fdst_modifier):
        """
        Auxiliary function.
        modifies an edge of the graph given modifiers
        sees __iadd__ and __isub__

        Exemples :
        ```
        g += a, b # adds en edge from a to b
        g += a, [b,c] # adds en edge from, a to b, a to c
        g += [a, b], c # adds en edge from, a to c, b to c
        g += [a, b], [c, d] # cartesian product

        g += g[a:b] # adds en edge from a to b
        ```
        args :
            self += other
            where other = a, b
            fsrc_modifier : fsrc_modifier(a)
            fdst_modifier : fdst_modifier(b)
        """
        # shorter arg name
        fsrc = fsrc_modifier
        ftgt = fdst_modifier
        if (not isinstance(other, tuple)) or len(other) != 2:
            raise TypeError(
                "Can not deduce what to do, use only 2 arguments please")

        def isnode(p): return isinstance(p, node)
        # conversion int -> node
        def conv(o): return self[o] if isinstance(o, int) else o
        parent, child = other

        # makes sure a and b are nodes/list[nodes]
        def aux(val):
            return [conv(o) for o in val] if isinstance(val, Iterable) else conv(val)
        p = aux(parent)
        c = aux(child)

        # graph += node, node
        if isnode(p) and isnode(c):
            fsrc(p, c.get_id())
            ftgt(c, p.get_id())
        # graph += List[node], node
        elif isinstance(p, Iterable) and all(map(isnode, p)):
            for pi in p:
                self.__edge_modifier_helper((pi, c), fsrc, ftgt)
        # graph += node, List[node]
        elif isnode(p) and isinstance(c, Iterable) and all(map(isnode, c)):
            for ci in c:
                self.__edge_modifier_helper((p, ci), fsrc, ftgt)

    def __iadd__(self, other):
        src_mod = node.add_child_id
        tgt_mod = node.add_parent_id
        self.__edge_modifier_helper(other, src_mod, tgt_mod)
        return self

    def __isub__(self, other):
        src_mod = node.remove_child_once
        tgt_mod = node.remove_parent_once
        self.__edge_modifier_helper(other, src_mod, tgt_mod)
        return self

    # Getters

    def get_input_ids(self):
        """returns a reference to the list"""
        return self.__inputs

    def get_output_ids(self):
        """returns a reference to the list"""
        return self.__outputs

    def get_id_node_map(self) -> Dict[int, node]: return self.__nodes

    def get_nodes(self) -> List[node]:
        return list(self.get_id_node_map().values())

    def get_node_ids(self) -> List[int]:
        return list(self.get_id_node_map().keys())

    def get_node_by_id(self, key: int) -> node:
        """
        Returns a reference to the node with the id :key:
        :raises: if the id is not found
        """
        try:
            return self.get_id_node_map()[key]
        except KeyError as k:
            s = f"The node with id: {key} was not found in graph : {repr(self)}"
            log.debug(
                f"The node with id {key} was not found in \n{repr(self)}")
            raise KeyError(s) from k

    def get_nodes_by_ids(self, *id_list):
        """
        Returns references to nodes with the ids :id_list:
        :raises: KeyError if an id is not found
        """
        return self[tuple(*id_list)]

    def is_input(self, nnode : int|node):
        if isinstance(nnode, node): nnode = nnode.get_id()
        assert isinstance(nnode, int)
        return nnode in self.get_input_ids()
    
    def is_output(self, nnode : int|node):
        if isinstance(nnode, node): nnode = nnode.get_id()
        assert isinstance(nnode, int)
        return nnode in self.get_input_ids()
    
    def is_terminal(self, nnode:int|node):
        return self.is_input(nnode) or self.is_output(nnode)
    
    def is_interior(self, nnode:int|node):
        return not self.is_terminal(nnode)

    def get_interior_node_ids(self) -> List[int]:
        """Returns nodes ids that are not input or output"""
        nodes_ids = self.get_node_ids()
        return list(filter(self.is_interior, nodes_ids))

    def get_info(self):
        """
        returns the information of the grap

        usage :
        inputs, outputs, nodes = graph.get_info()
        """
        return self.get_input_ids(), self.get_output_ids(), self.get_id_node_map()

    def copy(self):
        """Returns a copy of the graph"""
        i, o, n = self.get_info()
        copyClass = open_digraph(i.copy(), o.copy(), list(n.values()).copy())
        return copyClass

    def new_id(self):
        """
        Returns an ID that isnt in the graph
        """
        return max(self.get_node_ids(), default=-1)+1

    # Setters

    def set_inputs(self, inputs):
        self.__inputs = inputs
        return self

    def set_outputs(self, outputs):
        self.__outputs = outputs
        return self

    def set_nodes(self, nodes: Dict):
        self.__nodes = nodes
        return self

    # Adding elements in the graph
    def add_input_id(self, input_id: int):
        """Set the node @input_id as an input"""
        # ? TODO safing
        # Do we consider the case when we want to add an id wich as no node in the graph ?
        # + can add it twice
        self.get_input_ids().append(int(input_id))
        return

    def add_input_node(self, child_id: int) -> None:
        """Adds a new node which is an input pointing to the node with id :child_id:"""
        if isinstance(child_id, node):
            child_id = child_id.get_id()
        new_id = self.add_node()
        self += self[new_id:child_id]
        self.add_input_id(new_id)

    def add_output_id(self, output_id: int):
        """Set the node @output_id as an output"""
        # ? TODO safing
        self.get_output_ids().append(int(output_id))

    def add_output_node(self, parent_id: int) -> None:
        """Adds a new node which is an output pointed by the node with id :parent_id:"""
        n = self.add_node()
        self += self[parent_id:n]
        self.add_output_id(n)

    def add_node(self, label="", parents=None, children=None):
        """
        Adds a new node in the graph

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
        children = {} if children is None else children
        new_id = self.new_id()
        N = node(new_id, label, parents={}, children={})
        self[new_id] = N
        # linking edges
        try:
            for par, mul in parents.items():
                for _ in range(mul):
                    self += self[par:new_id]
            for chi, mul in children.items():
                for _ in range(mul):
                    self += self[new_id:chi]
        except KeyError as k:
            s = f"error while adding the node {repr(N)}"
            raise KeyError(s) from k
        return new_id

    def add_edge(self, src: int, tgt: int):
        """
        Adds an edge between :src: and :tgt:
        @src : parent ID
        @tgt : child ID

        raises KeyError - if one of the two IDs doesnt exist in the graph
        """
        src, tgt = int(src), int(tgt)
        self += self[src:tgt]

    def add_edges(self, edges):
        """
        Adds a list of edge

        :edges: list of oais (source -> target)
        :raises: KeyError - if an ID isn't in the graph
        """
        try:
            for src, tgt in edges:
                self += self[src: tgt]
        except KeyError as e:
            # better for debugging
            raise KeyError from e

    # Remove elements from the graph

    def remove_input_id(self, input_id: int):
        """
        Adds a new input id in the graph
        (the node is not removed from the graph)

        raises ValueError if not found
        """
        try:
            self.get_input_ids().remove(input_id)
        except ValueError as ve:
            s = f"remove_input_id(..., input_id: {input_id}) not found in {self.get_input_ids()}"
            raise ValueError(s) from ve

    def remove_output_id(self, output_id: int):
        """
        Remove an output id in the graph
        (the node is not removed from the graph)
        @Raise ValueError if not found
        """
        try:
            self.get_output_ids().remove(output_id)
        except ValueError as ve:
            s = f"remove_output_id(..., output_id: {output_id}) not found in {self.get_output_ids()}"
            raise ValueError(s) from ve

    def remove_edge(self, src: int, tgt: int):
        """
        Removes one edge connecting node at id @src with @tgt
        @src : The id of the source node
        @tgt : The id of the target node

        @raise KeyError - if an id isnt in the graph
        """
        src, tgt = int(src), int(tgt)
        self -= self[src:tgt]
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
                self -= self[src: tgt]
        except KeyError as k:
            s = f"error while remove_edges(g, list : {src_tgt_list})"
            raise KeyError(s) from k
        return self

    def remove_node_by_id(self, node_id: int):
        """
        Removes the node at id @node_id with all the edges connected to it
        @node_id : The id of the node to be removed

        @raise KeyError if not found
        """
        if isinstance(node_id, node):
            node_id = node_id.get_id()
        N = self[node_id]

        # each child appear his mutiplicity times
        list_child = [ch for ch, mul in N.get_children().items()
                      for _ in range(mul)]
        self -= self[node_id:list_child]
        # same
        list_parent = [par for par, mul in N.get_parents().items()
                       for _ in range(mul)]
        self -= self[list_parent:node_id]

        if node_id in self.get_input_ids():
            self.remove_input_id(node_id)

        elif node_id in self.get_output_ids():
            self.remove_output_id(node_id)

        del self.get_id_node_map()[node_id]

    def remove_nodes_by_ids(self, id_list):
        """
        @raise KeyError if not found
        """
        for id in id_list:
            self.remove_node_by_id(id)

    def remove_parallel_edges(self, src: int, tgt: int):
        """
        Removes all the edges connecting node at id @src with @tgt
        @src : The id of the source node
        @tgt : The id of the target node
        """
        src_node = self[src]
        mul = src_node.get_children()[tgt]
        list_to_remove = [tgt]*mul
        self -= self[src:list_to_remove]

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
            raise KeyError from k

    def is_well_formed(self):
        """
        Checks if the Graph respects the all the criterias

        1) input and output node must be in the graph
        2) input node single child and no parent
        3) output node single parent and no children
        4) each key in nodes corresponds to a node which has the key as id
        5) same multiplicity each side of an edge
        """
        from .graph_checker import Checker
        return Checker(self).perform()

    def add_inputs_outputs(self, inputs=0, outputs=0):
        """
        Adds inputs and outputs to the directed graph.

        This function adds a specified number of input and output nodes to the directed graph.
        Inputs and outputs are randomly connected to existing nodes in the graph.

        :inputs: number of input nodes to add. Defaults to 0.
        :outputs: number of output nodes to add. Defaults to 0.

        :raises: AssertionError If inputs or outputs are negative.

        Notes:
            - The function randomly selects existing nodes in the graph to connect to the new inputs and outputs.
            - Input nodes are labeled as 'i' followed by their ID.
            - Output nodes are labeled as 'o' followed by their ID.
            - If there are no existing nodes in the graph, no inputs or outputs are added.
        """
        assert inputs >= 0, "you must have positive number of inputs"
        assert outputs >= 0, "you must have positive number of outputs"
        nodes = self.get_interior_node_ids()
        if len(nodes) == 0:
            return

        for _ in range(inputs):
            child_id = random.sample(nodes, 1)[0]
            inp_id = self.add_node(children={child_id: 1})
            self.add_input_id(inp_id)
            self.get_node_by_id(inp_id).set_label(f"i{inp_id}")

        # Adding outputs ids
        for _ in range(outputs):
            parent_id = random.sample(nodes, 1)[0]
            outp_id = self.add_node(parents={parent_id: 1})
            self.add_output_id(outp_id)
            self.get_node_by_id(outp_id).set_label(f"o{outp_id}")

        return

    @classmethod
    def random(cls, n: int, bound: int, inputs: int = 0, outputs: int = 0,
               form: str = "free", number_generator: Callable[[], float] = random.random) -> object:
        """
        Generates a random graph based on specified parameters.

        Parameters:
        <n> (int): Number of nodes in the graph
        <bound> (int): Maximum absolute value for edge weights in the graph

        [inputs] (int, optional): Number of inputs, to add to the graph
        [outputs] (int, optional): Number of outputs, to add to the graph
        [form] (str, optional): Form of the generated graph. Possible forms :
            - "free": Random graph
            - "loop-free": Random graph with no self-loops
            - "DAG": Random (DAG)
            - "loop-free DAG": Random DAG with no self-loops
            - "oriented": Random graph with oriented edges
            - "loop-free oriented": Random graph with oriented edges and no self-loops
            - "undirected": Random undirected graph
            - "loop-free undirected": Random undirected graph with no self-loops
        [number_generator] (function, optional): random number generator from 0 to 1
              Default is random.random()

        Returns:
        g (open_digraph): Generated graph object

        Errors :
        ValueError: If any of the following conditions are violated:
            - n, bound, inputs, or outputs are positive
            - form must be valid
        """
        if n < 0:
            raise ValueError("Number of nodes <n> cannot be negative")
        if bound < 0:
            raise ValueError("Bound value cannot be negative")
        if inputs < 0:
            raise ValueError("Number of inputs cannot be negative")
        if outputs < 0:
            raise ValueError("Number of outputs cannot be negative")

        form = form.strip().lower()
        # shorter the name
        gen = number_generator
        b = bound
        rand_matrix = lambda **k: random_matrix(n,
                                                b, number_generator=gen, **k)
        if form == "free":
            matrix = random_matrix(n, b, number_generator=gen)
        elif form == "loop-free":
            matrix = rand_matrix(null_diag=True)
        elif form == "dag":
            matrix = rand_matrix(dag=True)
        elif "loop-free" in form and "dag" in form:
            matrix = rand_matrix(null_diag=True, dag=True)
        elif form == "oriented":
            matrix = rand_matrix(oriented=True)
        elif "loop-free" in form and "oriented" in form:
            matrix = rand_matrix(null_diag=True, oriented=True)
        elif form == "undirected":
            matrix = rand_matrix(undirected=True)
        elif "loop-free" in form and "undirected" in form:
            matrix = rand_matrix(null_diag=True, undirected=True)
        else:
            raise ValueError("Invalid form. Please choose a valid form.")

        g = open_digraph.graph_from_adjacency_matrix(matrix)
        # Adding inputs ids
        g.add_inputs_outputs(inputs=inputs, outputs=outputs)
        return g

    # NOT USED, but I let it here in comment
    # @classmethod
    # def rand_one_way_graph(cls,
    #                        n: int,
    #                        max_connected: int = 3,
    #                        max_weight: int = 3):
    #     """not required, this function has been written before adjency matrix part"""

    #     nodes = {i: node(i, f"{i}", {}, {}) for i in range(0, n)}
    #     g = open_digraph.empty().set_nodes(nodes)
    #     nids = g.get_node_ids()
    #     for src_id in nids:

    #         nb_co = min(randint(1, max_connected), n - 1)
    #         other_node = list(filter(lambda x: x != src_id, nids))
    #         targets = sample(other_node, nb_co)  # w/out rep
    #         targets = choices(other_node, k=nb_co)  # w/ rep

    #         for tgt_id in targets:
    #             for _ in range(randint(1, max_weight)):
    #                 g += g[src_id:tgt_id]
    #     return g

    def assign_unique_integers(self) -> Dict[int, int]:
        """
        Assigns unique integers to each node id in the graph,
        Ignores inputs and outputs

        Returns:
        Dict[int, int]: {node id : unique integer i, 0<=i<n}.
        """
        return {node_id: i for i, node_id in enumerate(self.get_interior_node_ids())}

    def adjacency_matrix(self) -> List[List[int]]:
        """
        Generates an adjacency matrix of the graph,
        Ignores inputs and outputs

        Returns:
        matrix (List[List[int]]): Adjacency matrix of the graph

        """
        # Get nodes ids whitout inputs and outputs, assigned to unique integer
        node_index_map: Dict[int, int] = self.assign_unique_integers()

        # Pre-allocation
        n: int = len(node_index_map)
        matrix: List[List[int]] = [[0] * n for _ in range(n)]

        # Iterate over each node and its children
        for node_id, node_index in node_index_map.items():
            children: Dict[int, int] = self.get_node_by_id(
                node_id).get_children()

            for child_id in children:
                if child_id in node_index_map:  # Ignore connections to input and output nodes
                    child_index: int = node_index_map[child_id]
                    matrix[node_index][child_index] = children[child_id]

        return matrix

    # dot -Tpng -o output.png test.dot

    def save_as_dot_file(self, filename: str, verbose=False):
        """
        saves the graph in .dot format, at the location specified by filename
        @verbose adds both the label and the id
        """
        from .graphviz_writter import GraphSaver
        GraphSaver(self, filename, verbose=verbose, node_format=None)
        
        
    from .graphviz_parser import from_dot_file
    
    def display(self, verbose=False, url=True):
        """
        displays the graph directly
        by printing a url by default

        @verbose adds both the label and the id
        @url if false try openning a temp svg
        """
        # saving as .dot
        with tempfile.NamedTemporaryFile(suffix=".dot", delete=False) as dot_file:
            dot_filename = dot_file.name
            self.save_as_dot_file(dot_filename, verbose=verbose)

        if url:  # gives url
            with open(dot_filename, 'r') as f:
                content = f.read()
            content2 = urllib.parse.quote(content, safe='')
            link = "https://dreampuf.github.io/GraphvizOnline/#"
            link += content2
            print(link)
        else:  # open tmp .svg
            with tempfile.NamedTemporaryFile(suffix=".svg", delete=False) as svg_file:
                svg_filename = svg_file.name
            command = ["dot", "-Tsvg", "-o", svg_filename, dot_filename]
            subprocess.run(command, check=True)
            webbrowser.open(svg_filename)

    @classmethod
    def graph_from_adjacency_matrix(cls, matrix):
        """
        Transforms the adhjancy matrix @matrix into a graph (open_digraph) ,
        and returns the tranformed graph without inputs nor outputs
        """
        n = len(matrix)
        g = cls.empty()
        for i in range(n):
            g.add_node(label=f"n{i}")
        for i in range(n):
            for j in range(n):
                for _ in range(matrix[i][j]):
                    g.add_edge(i, j)
        return g

    def is_cyclic(self):
        """tests if the graph is cyclic"""
        # a graph with no nodes is considered acyclic
        if len(self.get_nodes()) == 0:
            return False
        g = self.copy()
        while True:
            sink_found = False
            for node in g.get_nodes():
                if len(node.get_children()) == 0:
                    # Remove the sink node and break
                    g.remove_node_by_id(node)
                    sink_found = True
                    break
            # If no sink node is found, the graph is cyclic
            if not sink_found:
                return True
            # If all nodes are removed, the graph is acyclic
            if len(g.get_nodes()) == 0:
                return False

    def min_id(self): return min(self.get_node_ids(), default=0)
    def max_id(self): return max(self.get_node_ids(), default=0)

    def shift_indices(self, n: int):
        # old_id -> new_id
        old_new = {old: old + n for old in self.get_node_ids()}
        new_map = dict()
        for node in self.get_nodes():
            old = node.get_id()
            new = old_new[old]
            node.set_id(new)
            new_map[new] = node
            old_child = node.get_children()
            new_child = {}
            for kc, mul in old_child.items():
                new_child[old_new[kc]] = mul
            node.set_children(new_child)

            old_parent = node.get_parents()
            new_parent = {}
            for kc, mul in old_parent.items():
                new_parent[old_new[kc]] = mul
            node.set_parents(new_parent)

        inputs, outputs, _ = self.get_info()
        new_inputs = [None]*len(inputs)
        for i, inp in enumerate(inputs):
            new_inputs[i] = old_new[inp]
        self.set_inputs(new_inputs)
        new_outputs = [None]*len(outputs)
        for i, out in enumerate(outputs):
            new_outputs[i] = old_new[out]
        self.set_outputs(new_outputs)
        self.set_nodes(new_map)

    from .operations import iparallel, parallel, icompose, compose
    
    def is_empty(self) -> bool:
        cdt1 = not self.get_input_ids()
        cdt2 = not self.get_output_ids()
        cdt3 = not self.get_id_node_map()
        return cdt1 and cdt2 and cdt3
    
    def is_identity(self) -> bool:
        # TODO check if inputs and output are consise ?
        return all(map(self.is_terminal, self.get_nodes()))
    
    # One to one
    @classmethod
    def identity(cls, n):
        """
        Creates an identity directed graph with n nodes.

        This class method creates an identity directed graph with n nodes, where each node has a single input
        and a single output. The inputs and outputs are labeled sequentially as 'i0', 'i1', ..., 'in-1' and
        'o0', 'o1', ..., 'on-1', respectively.

        :n: the number of nodes in the identity graph.

        returns an identity directed graph with n nodes, each node having a single input and a single output.
        """
        g = cls.empty()
        inputs, outputs = [], []
        for i in range(n):
            in_id = g.add_node(label=f"i{i}")
            inputs.append(in_id)
            out_id = g.add_node(label=f"o{i}", parents={in_id: 1})
            # g[in_id].add_parent_id(out_id)
            outputs.append(out_id)
        g.set_inputs(inputs)
        g.set_outputs(outputs)
        return g

    def strongly_connected_components(self) -> Tuple[int, Dict]:
        """
        Returns the number of strongly connected components and a dictionary mapping nodes to their component index.

        Returns a Tuple[int, Dict]: A tuple containing two elements:
            - The number of strongly connected components in the graph.
            - A dictionary mapping each node to its corresponding component index.

        Example :
            Consider a directed graph with nodes A, B, C, and edges (A -> B), (B -> C), (C -> A).
            The function `connected_components()` will return (1, {'A': 0, 'B': 0, 'C': 0}),
            indicating that all nodes are in the same strongly connected component.
        """
        # performs dfs for the first time in the direction of the children
        ordered_visted_DFS1 = []
        visited = set()

        def Dfs1(current_node: node):
            visited.add(current_node.get_id())
            for current_child_id in current_node.get_children().keys():
                if current_child_id not in visited:
                    Dfs1(self[current_child_id])
            ordered_visted_DFS1.append(current_node.get_id())
        for n in self.get_nodes():
            if n.get_id() not in visited:
                Dfs1(n)

        # the strongly connected elements are then side by side in ordered_visted_DFS1
        # it remains to make dfs in the direction of the parents to separate the related parts

        # dfs2 call list
        call_list = ordered_visted_DFS1[::-1]
        visited = set()
        final_result = {}
        count_componant = 0
        for n in call_list:
            res = {}

            def Dfs2(start: node):
                visited.add(start.get_id())
                for p in start.get_parents().keys():
                    if p not in visited:
                        Dfs2(self[p])
                res[start.get_id()] = count_componant

            if n not in visited:
                Dfs2(self[n])
                final_result.update(res)
                count_componant += 1
        return (count_componant, final_result)

    
    # def open_digraphs(self):
    #     """
    #     No input output
    #     Returns:
    #     List[open_digraph]
    #     """
    #     # Number of connected components and the dictionary of all the nodes ids with the id of the component
    #     connected: Tuple[int, Dict[int, int]] = self.connected_components()

    #     # Dictionnary of graph's id with its nodes
    #     digraphs_nodes: Dict[int, node] = {}

    #     for node_id, connexion_id in connected[1].items():
    #         if connexion_id in digraphs_nodes:
    #             digraphs_nodes[connexion_id].append(self.get_node_by_id(node_id))
    #         else:
    #             digraphs_nodes[connexion_id] = [self.get_node_by_id(node_id)]
    #         # No input output

    #     # Final result
    #     digraphs: List[open_digraph] = []
    #     for connexion_nodes in digraphs_nodes.values():
    #         digraphs.append(open_digraph(inputs=[], outputs=[], nodes=connexion_nodes))

    #     return digraphs

    from .subgraph_extraction import extract_sub_graph

    def strongly_connected_sub_digraphs(self):
        """
        Decomposes a directed graph into open digraphs with inputs and outputs.

        This function decomposes a directed graph into a list of open digraphs, each containing
        inputs and outputs. It first identifies strongly connected components in the graph and then
        separates them into distinct open digraphs. Inputs and outputs are added to each open digraph
        based on the connections between nodes.

        Returns: List[open_digraph] each representing a distinct strongly connected component of the input graph.

        Notes:
            - Each open digraph in the list contains inputs and outputs, making it suitable for further analysis or processing.
            - Inputs and outputs are added to each open digraph based on the connections between nodes and their respective component IDs.
            - The resulting list contains open digraphs, which can be used independently or together for further computations.

        """
        # Number of connected components and the dictionary of all the nodes ids with the id of the component
        # connected : Dict[int, int]
        _, connected = self.strongly_connected_components()
        return self.extract_sub_graph(connected)


    def connected_components(self) -> Tuple[int, Dict]:
        """
            Determines the connected components of the directed graph.
            
        Returnsa a Tuple[int, Dict]: A tuple containing two elements:
            - The number of connected components in the graph.
            - A dictionary mapping each node ID to its corresponding component ID.
        """
        # Initialize component IDs for each node
        componant_id = {n: i for i, n in enumerate(self.get_node_ids())}

        # Determine connected components
        changed = True
        while changed:
            changed = False
            for nodeid in componant_id:
                # Check children for component ID updates
                for c_id in self[nodeid].get_children():
                    if componant_id[c_id] < componant_id[nodeid]:
                        changed = True
                        componant_id[nodeid] = componant_id[c_id]

                # Check parents for component ID updates
                for p_id in self[nodeid].get_parents():
                    if componant_id[p_id] < componant_id[nodeid]:
                        changed = True
                        componant_id[nodeid] = componant_id[p_id]

        # Reassign component IDs to ensure consecutive integers starting from 0
        id_usesed_for_componant_id = {}
        count = 0
        for k in componant_id.values():
            if k not in id_usesed_for_componant_id:
                id_usesed_for_componant_id[k] = count
                count += 1
        componant_id = {k: id_usesed_for_componant_id[v] for k, v in componant_id.items()}

        return (count, componant_id)
    
    def open_digraphs(self):
        """
        Decomposes a directed graph into open digraphs with inputs and outputs.
        
        See extract_sub_graph
        
        This function decomposes a directed graph into a list of open digraphs, each containing
        inputs and outputs. It first identifies strongly connected components in the graph and then
        separates them into distinct open digraphs. Inputs and outputs are added to each open digraph
        based on the connections between nodes.

        Returns: List[open_digraph] each representing a distinct strongly connected component of the input graph.

        Notes:
            - Each open digraph in the list contains inputs and outputs, making it suitable for further analysis or processing.
            - Inputs and outputs are added to each open digraph based on the connections between nodes and their respective component IDs.
            - The resulting list contains open digraphs, which can be used independently or together for further computations.

        """
        # Number of connected components and the dictionary of all the nodes ids with the id of the component
        # connected : Dict[int, int]
        _, connected = self.connected_components()
        return self.extract_sub_graph(connected)
    
    def normalize_ids(self):
        """
        passed by reference /!\ side effect
        """
        current_id = 0
        association = dict()
        for nid in self.get_node_ids():
            if nid not in association:
                association[nid] = current_id
                current_id += 1
        
        new_nodes = dict()
        for nid, nnode in self.get_id_node_map().items():
            new_id = association[nid]
            nnode.set_id(new_id)
            nnode.set_children({association[c] : mul for c, mul in nnode.get_children().items()})
            nnode.set_parents({association[c] : mul for c, mul in nnode.get_parents().items()})
            new_nodes[new_id] = nnode
            
        self.set_nodes(new_nodes)
        conv = lambda x : association[x]
        self.set_inputs(list(map(conv, self.get_input_ids())))
        self.set_outputs(list(map(conv, self.get_output_ids())))


if __name__ == '__main__':
    ...