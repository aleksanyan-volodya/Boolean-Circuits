from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ..open_digraph import open_digraph
    from ..boolean_circuit import BoolCircuit
    from ..node_class import node
import logging as log


class FormCheck:

    def is_well_formed(self: open_digraph):
        """
        Checks if the Graph respects the all the criterias

        1) input and output node must be in the graph
        2) input node single child and no parent
        3) output node single parent and no children
        4) each key in nodes corresponds to a node which has the key as id
        5) same multiplicity each side of an edge
        """
        from ..open_digraph import open_digraph
        from ..boolean_circuit import BoolCircuit
        if isinstance(self, open_digraph):
            return self.__is_well_formed_open_digraph()
        elif isinstance(self, BoolCircuit):
            return self.__is_well_formed_bool_circ()
        else:
            t = type(self)
            raise RuntimeError(
                "Doesnt how to check is a {} is well formed".format(t))

    def __is_well_formed_bool_circ(self: open_digraph):
        what_to_check = [
            self.__is_well_formed_open_digraph,
            self.__has_boolean_nodes,
            self.__copy_node_degree,
        ]

        return self.check(what_to_check)

    def __is_well_formed_open_digraph(self: open_digraph):
        what_to_check = [
            # input and output node must be in the graph
            self.__input_and_output_in,
            # input node single child and no parent
            self.__inputs_single_child,
            # output node single parent and no children
            self.__outputs_single_parents,
            # each key in nodes corresponds to a node which has the key as id
            self.__consistent_id_node_mapping,
            # same multiplicity each side of an edge
            self.__consistent_edges,
        ]
        return self.check(what_to_check)

    def __input_and_output_in(self: open_digraph) -> bool:
        for inp in self.get_input_ids():
            if inp not in self:
                log.debug(f"input id:{inp} not in the graph")
                return False
        for out in self.get_output_ids():
            if out not in self:
                log.debug(f"output id:{inp} not in the graph")
                return False
        return True

    def __inputs_single_child(self: open_digraph) -> None:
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
        return True

    def __outputs_single_parents(self: open_digraph) -> None:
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
        return True

    def __consistent_id_node_mapping(self: open_digraph):
        for k, n in self.get_id_node_map().items():
            if k != n.get_id():
                log.debug(f"{k}does not correspond to {repr(n)}")
                return False
        return True

    def __consistent_edges(self: open_digraph):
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

    def __has_boolean_nodes(self: BoolCircuit):
        type_node_cheker = [
            node.is_and,
            node.is_or,
            node.is_not,
            node.is_copy,
            node.is_zero,
            node.is_one,
            node.is_xor,
        ]
        for xnode in self.get_nodes():
            if len([check(xnode) for check in type_node_cheker]) == 0:
                log.debug("A node should be a boolean node, got {}".format(
                    xnode.get_label()))
                return False
        return True

    def check(self, what_to_check):
        for check in what_to_check:
            if not check():
                # print(f"check {check}: failed")
                return False
        return True

    def __copy_node_degree(self: BoolCircuit):
        for node in self.get_nodes():
            if node.is_copy() and node.indegree != 1:
                return False


if __name__ == "__main__":
    ...
