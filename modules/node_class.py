import logging as log
from typing import Callable, Dict

from .utils import print_id_mul, sub

log.basicConfig(format='%(levelname)s:%(message)s', level=log.WARNING)

# def import_module(module_name):
#     def decorator(func):
#         def wrapper(*args, **kwargs):
#             imported_module = __import__(module_name)
#             locals()[module_name] = imported_module
#             return func(*args, **kwargs)
#         return wrapper
#     return decorator


class node:
    __id: int
    __label: str
    __parents: Dict[int, int]
    __children: Dict[int, int]

    AND = '&'
    OR = '|'
    NOT = '~'
    COPY = ''
    ZERO = '0'
    ONE = '1'
    XOR = '^'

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

    def __hash__(self):
        # conversion of dict into tuple of tuple to grant ordering
        parents_tuple = tuple(sorted(self.__parents.items()))
        children_tuple = tuple(sorted(self.__children.items()))
        return hash((self.__id, self.__label, parents_tuple, children_tuple))

    # Getters

    def get_id(self): return self.__id

    def get_label(self): return self.__label
    
    def get_formatted_label(self):
        import re
        s = self.__label
        motifs = re.findall(r'_\d+', s)
        for m in motifs:
            s = s.replace(m, sub(m.replace("_", "")))
        return s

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

    def is_and(self) -> bool: return self.get_label() == self.AND
    def is_or(self) -> bool: return self.get_label() == self.OR
    def is_not(self) -> bool: return self.get_label() == self.NOT
    def is_copy(self) -> bool: return self.get_label() == self.COPY
    def is_zero(self) -> bool: return self.get_label() == self.ZERO
    def is_one(self) -> bool: return self.get_label() == self.ONE
    def is_xor(self) -> bool: return self.get_label() == self.XOR

    def is_copy_delete(
        self) -> bool: return self.is_copy() and len(self.get_children()) == 0

    def bget_children(self, unckecked=False):
        if self.is_copy():
            return list(self.get_children().keys())
        elif unckecked or self.is_and() or self.is_or() or self.is_not() or self.is_zero() or self.is_one() or self.is_xor():
            return list(self.get_children().keys())[0]
        else:
            raise Exception("bro what are you doing, use get children")

    def getlistparentmul(self):
        return [k for k, v in self.get_parents().items() for _ in range(v)]

    def getlistchildmul(self):
        return [k for k, v in self.get_children().items() for _ in range(v)]

    def is_bit(self):
        return self.is_one() or self.is_zero()

    def get_unique_parents(self, uncheked=False):
        assert uncheked or self.get_label() == node.COPY or self.get_label(
        ) == node.NOT, "is garentee that has a unique parent"
        r = self.getlistparentmul()
        assert len(r) == 1
        return r[0]
    
    def is_neutral(self):
        return (self.is_and() or self.is_or() or self.is_xor()) and len(self.get_parents()) == 0

    def is_alone(self):
        return len(self.get_children()) == 0 and len(self.get_parents()) == 0
