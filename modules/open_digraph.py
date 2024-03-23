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

try:
    from matrix import random_matrix
except:
    from .matrix import random_matrix

warnings.filterwarnings("always", module=__name__)
log.basicConfig(format='%(levelname)s:%(message)s', level=log.CRITICAL)

SUP = {
    "0": "⁰", "1": "¹", "2": "²", "3": "³", "4": "⁴", "5": "⁵", "6": "⁶",
    "7": "⁷", "8": "⁸", "9": "⁹", "a": "ᵃ", "b": "ᵇ", "c": "ᶜ", "d": "ᵈ",
    "e": "ᵉ", "f": "ᶠ", "g": "ᵍ", "h": "ʰ", "i": "ᶦ", "j": "ʲ", "k": "ᵏ",
    "l": "ˡ", "m": "ᵐ", "n": "ⁿ", "o": "ᵒ", "p": "ᵖ", "q": "۹", "r": "ʳ",
    "s": "ˢ", "t": "ᵗ", "u": "ᵘ", "v": "ᵛ", "w": "ʷ", "x": "ˣ", "y": "ʸ",
    "z": "ᶻ", "A": "ᴬ", "B": "ᴮ", "C": "ᶜ", "D": "ᴰ", "E": "ᴱ", "F": "ᶠ",
    "G": "ᴳ", "H": "ᴴ", "I": "ᴵ", "J": "ᴶ", "K": "ᴷ", "L": "ᴸ", "M": "ᴹ",
    "N": "ᴺ", "O": "ᴼ", "P": "ᴾ", "Q": "Q", "R": "ᴿ", "S": "ˢ", "T": "ᵀ",
    "U": "ᵁ", "V": "ⱽ", "W": "ᵂ", "X": "ˣ", "Y": "ʸ", "Z": "ᶻ", "+": "⁺",
    "-": "⁻", "=": "⁼", "(": "⁽", ")": "⁾"}


def print_id_mul(d: Dict[int, int], delim=" "):
    res = ""
    for k, v in d.items():
        res += str(k)
        for ch in str(v):
            res += SUP[ch]
        res += delim
    return res

# TODO Surcharge d'operateur ?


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

    def __str__(self):
        i, l, p, c = self.get_info()
        return f"Node ID: {i} (Labeled \"{l}\"); Parents: {print_id_mul(p)} Children: {print_id_mul(c)}"

    def __repr__(self) -> str:
        t = " "*4
        i, l, p, c = self.get_info()
        return f"Node {{id: {i} label: \"{l}\" parents: {p} children: {c}}}"

    def __eq__(self, other):
        if not isinstance(other, node):
            return False
        return (
            self.__id == other.__id and
            self.__label == other.__label and
            self.__parents == other.__parents and
            self.__children == other.__children
        )

    def __del__(self):
        # useless lol
        # log.debug(f"deletation of {repr(self)}")
        del self.__id
        del self.__label
        del self.__children
        del self.__parents

    # Getters
    def get_id(self): return self.__id

    def get_label(self): return self.__label

    def get_parents(self):
        """returns a reference to __parents"""
        return self.__parents

    def get_children(self):
        """returns a reference to __children"""
        return self.__children

    def get_info(self):
        """
        returns the information of the node

        usage :
        node_id, label, parents, childs = node.get_info()
        """
        return self.get_id(), self.get_label(), self.get_parents(), self.get_children()

    def copy(self):
        """returns a copy of the node"""
        i, l, p, c = self.get_info()
        # no need to .copy dict because did in node__init__
        # (even we should imo)
        copyClass = node(i, l, p, c)
        return copyClass

    # Setters

    # return self to compose setters
    # ex: n.set_id(1).set_label("one")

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

    def __log_and_raise_key_error(self, other_id, k, rel):
        """rel = \"parent\" or \"child\""""
        node_id, label, _, _ = self.get_info()
        s = f"The node {label} (id: {node_id}) doesn't have a {rel} with id {other_id}"
        log.debug(f"The {rel} id {other_id} is not find in " + repr(self))
        raise KeyError(s) from k

    # strategy pattern
    def __add_parent_or_child_id_aux(self, key: int, fget: Callable[[], Dict]):
        """
        Auxiliary function. Increase/set to one the key of a dict given a getter function
        :fget: fun () -> Dict[int,int]
        :raises KeyError: if the key does not exists
        """
        if key in fget().keys():
            fget()[key] += 1
        else:
            fget()[key] = 1

    def add_parent_id(self, parent_id: int) -> None:
        """
        Adds/increase the parent_id in nodes' parents
        @parent_id : int
        raise @KeyError if the key does not exists
        """
        try:
            self.__add_parent_or_child_id_aux(parent_id, self.get_parents)
        except KeyError as k:
            self.__log_and_raise_key_error(parent_id, k, "parent")

    def add_child_id(self, child_id: int) -> None:
        """
        Adds/increase the child_id in nodes' childs
        @child_id : int
        raises @KeyError if the key does not exists
        """
        try:
            self.__add_parent_or_child_id_aux(child_id, self.get_children)
        except KeyError as k:
            self.__log_and_raise_key_error(child_id, k, "child")

    # strategy pattern
    def __remove_parent_or_child_once_aux(self, key, fget: Callable[[], Dict]):
        """
        Auxiliary function
        Decrease/delete the key of a dict given a getter function
        @fget : fun () -> Dict[int,int]
        raises @KeyError if the key does not exists
        """
        id = int(key)
        if fget()[id] <= 1:
            del fget()[id]
        else:
            fget()[id] -= 1

    def remove_parent_once(self, parent_id):
        """
        Decrease/delete the parent_id in nodes' parents
        @parent_id : int
        raises KeyError if the key does not exists
        """
        try:
            self.__remove_parent_or_child_once_aux(parent_id, self.get_parents)
        except KeyError as k:
            self.__log_and_raise_key_error(parent_id, k, "parent")

    def remove_child_once(self, child_id):
        """
        Remove a multipilicity of @child_id node
        @child_id : the id of the child

        @raise KeyError - if the id doesnt exist
        """
        try:
            self.__remove_parent_or_child_once_aux(child_id, self.get_children)
        except KeyError as k:
            self.__log_and_raise_key_error(child_id, k, "child")

    def remove_parent_id(self, parent_id):
        """
        Completely remove the @parent_id node
        parent_id : the id of the parent
        raises KeyError - if the id doesnt exist
        """
        p_id = int(parent_id)  # duck typing
        try:
            del self.get_parents()[p_id]
        except KeyError as k:
            self.__log_and_raise_key_error(parent_id, k, "parent")

    def remove_child_id(self, child_id):
        """
        Completely remove the @child_id node
        child_id : the id of the child
        raises KeyError - if the id doesnt exist
        """
        c_id = int(child_id)
        try:
            del self.get_children()[c_id]
        except KeyError as k:
            self.__log_and_raise_key_error(child_id, k, "child")

    def indegree(self) -> int:
        """Number of incoming edge"""
        return sum(self.get_parents().values())

    def outdegree(self) -> int:
        """Number of outcoming edge"""
        return sum(self.get_children().values())

    def degree(self) -> int:
        """Number of in and outcoming edge"""
        return self.indegree() + self.outdegree()

    def is_and(self) -> bool: return self.get_label() == bool_circ.AND
    def is_or(self) -> bool: return self.get_label() == bool_circ.OR
    def is_not(self) -> bool: return self.get_label() == bool_circ.NOT
    def is_copy(self) -> bool: return self.get_label() == bool_circ.COPY
    def is_zero(self) -> bool: return self.get_label() == bool_circ.ZERO
    def is_one(self) -> bool: return self.get_label() == bool_circ.ONE
    def is_xor(self) -> bool: return self.get_label() == bool_circ.XOR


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

    def get_node_ids_nor_input_nor_output(self) -> List[int]:
        """Returns nodes ids that are not input or output"""
        nodes_ids = self.get_node_ids()
        inputs_ids = self.get_input_ids()
        outputs_ids = self.get_output_ids()
        return list(set(nodes_ids)-set(inputs_ids)-set(outputs_ids))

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
        # input and output node must be in the graph
        for inp in self.get_input_ids():
            if inp not in self:
                log.debug(f"input id:{inp} not in the graph")
                return False
        for out in self.get_output_ids():
            if out not in self:
                log.debug(f"output id:{inp} not in the graph")
                return False

        # input node single child and no parent
        for inp in self.get_input_ids():
            node_imp = self[inp]
            rep = repr(node_imp)
            if len(node_imp.get_parents()) != 0:
                print(node_imp.get_parents())
                log.debug(f"input {rep} should not have a parent")
                return False
            if len(node_imp.get_children()) != 1:
                log.debug(f"input {rep} should have only one child")
                return False
            if sum(node_imp.get_children().values()) != 1:
                log.debug(f"input {rep} child'mul must be 1")
                return False

        # output node single parent and no children
        for out in self.get_output_ids():
            node_out = self[out]
            rep = repr(node_out)
            if len(node_out.get_children()) != 0:
                log.debug(f"output {rep} should not have a children")
                return False
            if len(node_out.get_parents()) != 1:
                log.debug(f"output {rep} should have only one parent")
                return False
            if sum(node_out.get_parents().values()) != 1:
                log.debug(f"output {rep} parent'mul must be 1")
                return False

        # each key in nodes corresponds to a node which has the key as id
        for k, n in self.get_id_node_map().items():
            if k != n.get_id():
                log.debug(f"{k}does not correspond to {repr(n)}")
                return False

        # same multiplicity each side of an edge
        for n in self.get_nodes():
            num = n.get_id()
            for c, mul in n.get_children().items():
                p = self[c].get_parents()
                if (num not in p or p[num] != mul):
                    log.debug(f"Two nodes are linked but multiplicity does not correlate "
                              f"{repr(n)} parent of {repr(self[c])}")
                    return False
            for p, mul in n.get_parents().items():
                c = self[p].get_children()
                if (num not in c or c[num] != mul):
                    log.debug(f"Two nodes are linked but multiplicity does not correlate "
                              f"{repr(n)} child of {repr(self[p])}")
                    return False
        return True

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
        nodes = self.get_node_ids_nor_input_nor_output()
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
        return {node_id: i for i, node_id in enumerate(self.get_node_ids_nor_input_nor_output())}

    def adjacency_matrix(self) -> List[List[int]]:
        """
        Generates an adjacency matrix of the graph,
        Ignores inputs and outputs

        Returns:
        matrix (List[List[int]]): Adjacency matrix of the graph

        """
        # Get nodes ids whitout inputs and outputs, assigned to unique integer
        node_index_map: Dict[int, int] = self.assign_unique_integers()

        # Initialize the adjacency matrix with zeros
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
        if not filename.endswith(".dot"):
            filename = filename + ".dot"
        print("Saving in " + filename + "...", end="")
        fichier = open(filename, "w")
        fichier.write("digraph {\n")
        inputs, outputs, _ = self.get_info()
        fichier.write("\t// Inputs and outputs declaration :\n")
        # transparent nodes for inputs and outputs
        st_str = "\tstart[label=\"\", shape=plaintext];\n"
        end_str = "\tend[label=\"\", shape=plaintext];\n"
        fichier.write(st_str if inputs else "")
        fichier.write(end_str if outputs else "")
        fichier.write("\n\t// Nodes declaration :\n")
        for n in self.get_nodes():
            name = "{}".format(n.get_id())
            sup = f"({name})" if verbose else ""
            lab = "[label=\"{}\"]".format(n.get_label() + sup)
            fichier.write("\t" + name + lab + ";\n")

        fichier.write("\n\t// Inputs and outputs\n")
        for inp in inputs:
            fichier.write(f"\tstart -> {inp};\n")
        for out in outputs:
            fichier.write(f"\t{out} -> end;\n")
        fichier.write("\n\t// Nodes :\n")
        for src_id, _ in self.get_id_node_map().items():
            # each child appears its multiplicity of times
            list_child = [str(ch) for ch, mul in self[src_id].get_children().items()
                          for _ in range(mul)]
            if len(list_child) == 0:
                continue
            fichier.write(f"\t{src_id} -> " + ", ".join(list_child) + ";\n")
        fichier.write("}\n")
        fichier.close()
        print("\033[92mSuccesfully saved\033[0m")

    def from_dot_file(self, dotfilename: str):
        """
        which reads a .dot file and creates an open_digraph from it
        """
        assert (dotfilename.endswith('.dot'))
        # not eof
        def is_empty_line(l): return l.strip() == "" and l.endswith("\n")
        def is_comment(l): return l.strip().startswith('//')
        # End Of File
        def is_eof(l): return not is_empty_line(l) and not l

        def next_line(f):
            l: str = f.readline()
            while is_comment(l) or is_empty_line(l) or l.strip() == "}":
                l: str = f.readline()
            return None if is_eof(l) else l.strip()

        regex_edge = r'(\w+)\s*->\s*((?:\w+\s*,\s*)*\w+)'
        regex_node_declaration = r'\b(\w+)\b(?:.*label="([^"]*)")?'

        # stores as "token"/string litteral as it is in the file (with label)
        node_of_graph = []
        edges_of_graph = []
        # TODO Linked list ?

        file = open(dotfilename, 'r')
        first_line = next_line(file)
        assert ("digraph" in first_line)
        # extract information
        for line in iter(lambda: next_line(file), None):
            if '->' in line:  # expect edge ex: A -> B
                couple = re.findall(regex_edge, line)[0]
                source, targets = couple[0], couple[1].split(', ')
                for tgt in targets:
                    edges_of_graph.append((source, tgt))
            else:  # expect node declaration ex: A[label="A"]
                label_match = re.search(regex_node_declaration, line)
                if not label_match:
                    warnings.warn("could not read line: {}".format(line))
                    continue
                node, label = label_match.groups()
                node_details = (node, label if label else "")
                node_of_graph.append(node_details)
        file.close()
        # useless but we love it
        node_of_graph = sorted(node_of_graph, key=lambda x: x[0])

        # building the graph
        g = open_digraph.empty()
        litid_id = dict()
        for (litteral_id, label) in node_of_graph:
            if litteral_id == 'start' or litteral_id == 'end':
                continue
            new_id = g.add_node(label=label)
            litid_id[litteral_id] = new_id

        # convert lit ids into graph's ids of edges
        n = len(edges_of_graph)
        # cannot modify tuple in place
        edges_graph_id = [None] * n
        while edges_of_graph:
            e = edges_of_graph.pop()
            n -= 1
            s, t = e
            if s != 'start':
                s = litid_id[s]
            if t != 'end':
                t = litid_id[t]
            edges_graph_id[n] = (s, t)

        for c in edges_graph_id:
            if c[0] == 'start':
                g.add_input_id(c[1])
            elif c[1] == 'end':
                g.add_output_id(c[0])
            else:
                g.add_edge(c[0], c[1])
        return g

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

    def iparallel(self, g):
        """
        Creates a parallel composition of two directed graphs.
        The resulting graph contains all the nodes and edges of both input graphs.

        :g: The graph to compose in parallel with the current graph.

        The composed graph, which is stored in the current instance.
        """
        if g == open_digraph.empty():
            return self

        M1: int = self.max_id()
        M2: int = g.max_id()

        if M1 > M2:
            Max: int = M1
            Min: int = g.min_id()
        else:
            Max: int = M2
            Min: int = self.min_id()

        # Shift all ids of self so there is no conflict
        self.shift_indices(Max-Min+1)

        # self will not share the nodes of g
        self.get_id_node_map().update(g.get_id_node_map().copy())
        self.get_input_ids().extend(g.get_input_ids().copy())
        self.get_output_ids().extend(g.get_output_ids().copy())

        return self

    @classmethod
    def parallel(cls, g1, g2) -> object:
        """
        Creates a parallel composition of two directed graphs.
        g1: The first graph to compose in parallel.
        g2: The second graph to compose in parallel.

        returns the composed graph resulting from the parallel composition of g1 and g2.
        """
        return g1.copy().iparallel(g2)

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
            g[in_id].add_parent_id(out_id)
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

    def icompose(self, f1):
        """
        Composes the current directed graph with another graph.

        The resulting graph is stored in the current instance.

        :f1: The graph to compose with the current graph.

        The composed graph, which is stored in the current instance.

        Notes:
           - The composition is performed by connecting the outputs of the current graph to the inputs
             of the other graph, preserving the connections between the nodes.
           - The IDs of the nodes in the composed graph are shifted to avoid conflicts between the
             IDs of the two graphs.
        """
        # so f1is not modified
        f = f1.copy()

        if self == open_digraph.identity(len(f.get_output_ids())):
            # cannot do self = ...
            self.set_inputs(f.get_input_ids())
            self.set_outputs(f.get_output_ids())
            self.set_nodes(f.get_id_node_map())
            return self
        if f == open_digraph.identity(len(self.get_input_ids())):
            return self

        M1: int = self.max_id()
        M2: int = f.max_id()

        if M1 > M2:
            Max: int = M1
            Min: int = f.min_id()
        else:
            Max: int = M2
            Min: int = self.min_id()

        # Shift all ids of self so there is no conflict
        self.shift_indices(Max-Min+1)

        inputs = self.get_input_ids().copy()
        outputs = f.get_output_ids().copy()
        assert len(inputs) == len(
            outputs), "The graph must have the same amount of inputs as the other's outputs"

        self.get_id_node_map().update(f.get_id_node_map())

        # parent to child directly
        for inp, outp in zip(inputs, outputs):
            parents = list(self.get_node_by_id(outp).get_parents().keys())
            children = list(self.get_node_by_id(inp).get_children().keys())

            self.remove_node_by_id(inp)
            # self.remove_input_id(inp)
            self.remove_node_by_id(outp)
            self.add_edge(parents[0], children[0])
            # self.add_edge(parents[0], inp)
        self.set_inputs(f.get_input_ids())
        return self

    @classmethod
    def compose(cls, f1, f2):
        """
        Composes two directed graphs.

        f1: The first graph to compose.
        f2: The second graph to compose.

        returns: The composed graph resulting from the composition of f1 and f2.
        """
        return f1.copy().icompose(f2)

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

    def extract_sub_graph(self, connected):
        # Dictionnary of graph's id with its nodes
        digraphs_nodes: Dict[int, List[List[int], List[int], List[node]]] = {}

        for node_id, connexion_id in connected.items():
            new_node: node = self.get_node_by_id(node_id).copy()
            if connexion_id in digraphs_nodes:
                digraphs_nodes[connexion_id][2].append(new_node)
            else:
                digraphs_nodes[connexion_id] = [[], [], [new_node]]

            # Try to add inputs
            for parent_id in new_node.get_parents():
                if connected[parent_id] != connexion_id:
                    parent = self.get_node_by_id(parent_id).copy()
                    parent.set_parents({})
                    parent.set_children({node_id: 1})

                    digraphs_nodes[connexion_id][0].append(parent_id)
                    digraphs_nodes[connexion_id][2].append(parent)

            # Try to add outputs
            for child_id in new_node.get_children():
                if connected[child_id] != connexion_id:
                    child = self.get_node_by_id(child_id).copy()
                    child.set_children({})
                    child.set_parents({node_id: 1})

                    digraphs_nodes[connexion_id][1].append(child_id)
                    digraphs_nodes[connexion_id][2].append(child)

        # Starting output and input added
        for inp in self.get_input_ids():
            digraphs_nodes[connected[inp]][0].append(inp)
        # Starting output and input added
        for outp in self.get_output_ids():
            digraphs_nodes[connected[outp]][1].append(outp)

        # Final result
        digraphs: List[open_digraph] = []
        for connexion_nodes in digraphs_nodes.values():
            digraphs.append(
                open_digraph(connexion_nodes[0],
                             connexion_nodes[1],
                             connexion_nodes[2]))

        return digraphs
    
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

    # TP7
    def Dijkstra(self, src: int, tgt: int|None = None, direction: int|None = None) -> Tuple[Dict[int, int], Dict[int, int]]:
        """
        Searches shortest distances to other nodes in the graph and the previous node in paths for each node starting from the src node id
        if tgt node id is not None, then the algorithms stops as soon as it hits the target node

        Parameters:
        <src> (int): The source node id
        [tgt] (int|None): The target node id
            Default is None
        [direction] (int|None): The direction on which the algorithme will work
            if direction is set to 1, then only looks for parents
            if direction is set to -1, then only looks for children
            if direction is set to None, then looks both ways
            Default is None

        Returns:
        Tuple[dist, prev]: Tuple composed of dist and prev 
        if tgt is not specified then
            - dist (Dict[int, int]): Dictionary containing the shortest distances from the source node to each node
            - prev (Dict[int, int]): Dictionary containing the previous node in the shortest path for each node
        else
            - dist (Dict[int, int]): Dictionary containing the shortest distances from the source node all seen nodes
            - prev (Dict[int, int]): Dictionary containing the previous node in the shortest path for each node seen
        """
        assert (direction == None or direction == 1 or direction == -1), "The only accepted valeus for direction are None/1/-1"
        assert (src in self), "The sourc node has to be in the graph"
        if tgt != None:
            assert (tgt in self), "The target has to be in the graph"

        Q: List[int] = [src]
        dist: Dict[int, int] = {src: 0}
        prev: Dict[int, int] = {}
        neighbours: Set[int]
        current_node: int = src

        while Q != []:
            current_node = min(Q, key = lambda q: dist[q])
            Q.remove(current_node)

            # Determine neighbors based on direction
            if direction == 1:
                neighbours = set(self.get_node_by_id(current_node).get_children().keys())
            elif direction == -1:
                neighbours = set(self.get_node_by_id(current_node).get_parents().keys())
            elif direction == None:
                neighbours = set(self.get_node_by_id(current_node).get_parents().keys())
                neighbours |= set(self.get_node_by_id(current_node).get_children().keys())

            # Update distances and previous nodes
            for neighbour in neighbours:
                if neighbour not in dist:
                    Q.append(neighbour)
                if (neighbour not in dist) or (dist[neighbour] > dist[current_node]):
                    dist[neighbour] = dist[current_node] + 1
                    prev[neighbour] = current_node
                
                # If target node is found, return the result
                if neighbour == tgt:
                    return dist, prev
        return dist, prev

    def shortest_path(self, src: int, tgt: int, direction: int|None = None) -> Dict[int, int]:
        """
        Searches the shortest path from src node id to tgt node id

        Parameters:
        <src> (int): The source node id
        <tgt> (int): The target node id
        [direction] (int|None): The direction on which the algorithm will work
            if direction is set to 1, then only looks for parents
            if direction is set to -1, then only looks for children
            if direction is set to None, then looks both ways
            Default is None

        Returns:
        Dict[int, int]: Dictionary associating for each node id in the path its next node id 
        """
        dist, prev = self.Dijkstra(src, tgt, direction)
        Q: Dict[int, int] = {prev[tgt]:tgt}

        while dist[tgt] > 1:
            tgt = prev[tgt]
            dist, prev = self.Dijkstra(src, tgt, direction)
            Q[prev[tgt]] = tgt
        return Q

    def commun_ancestors(self, src: int, tgt: int) -> Dict[int, Tuple[int, int]]:
        """
        Searches all the commun ancestors of src and tgt nodes
        For every commun ancestor node, it searches the distance from src and target 

        Parameters:
        <src> (int): The source node id
        <tgt> (int): The target node id

        Returns:
        Dict[int, distances]: Dictionary associating to each commun ancestor the distances 
            - distances (Tuple[int, int]): Tuple containing the distance from key node to source and from key node to target
        """
        acestors_src: Dict[int, int] = self.Dijkstra(src, direction = 1)
        acestors_tgt: Dict[int, int] = self.Dijkstra(tgt, direction = 1)
        return {key: (acestors_src[key], acestors_tgt[key]) for key in acestors_src if key in acestors_tgt}

class bool_circ(open_digraph):
    AND = '&'
    OR = '|'
    NOT = '~'
    COPY = ''
    ZERO = '0'
    ONE = '1'
    XOR = '^'

    def __init__(self, g: open_digraph):
        assert not g.is_cyclic(), "A boolean circuit should not be cyclic"
        inputs, outputs, nodes = g.get_info()
        super().__init__(inputs, outputs, list(nodes.values()))

    def is_well_formed(self):
        for node in self.get_nodes():
            if node.is_copy() and node.indegree != 1:
                return False
        return not (self.is_cyclic())


if __name__ == '__main__':
    ...