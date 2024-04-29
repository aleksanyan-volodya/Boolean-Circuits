from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ..boolean_circuit import bool_circ
    from ..node_class import node


class Evaluation():
    def apply_copy_transform(self, n: node):  # the node is COPY
        # TODO compress
        P: int = list(n.get_parents().keys())[0]
        C = self[n].get_children().keys()
        if (self[P].is_zero()):
            for c in C:
                inp = self.add_node(node.ZERO)
                self.add_input_id(inp)
                self.add_edge(inp, c)

            self.remove_node_by_id(P)
            self.remove_node_by_id(n.get_id())
        if (self[P].is_one()):
            for c in C:
                inp = self.add_node(node.ONE)
                self.add_input_id(inp)
                self.add_edge(inp, c)

            self.remove_node_by_id(P)
            self.remove_node_by_id(n.get_id())

    def apply_no_transform(self: bool_circ, n: node):  # the node is NOT
        # TODO compress
        P: int = list(n.get_parents().keys())[0]
        if (self[P].is_one()):
            n.set_labelnode(node.ZERO)
            self.add_input_id(n.get_id())
            self.remove_node_by_id(P)
        if (self[P].is_zero()):
            n.set_labelnode(node.ONE)
            self.add_input_id(n.get_id())
            self.remove_node_by_id(P)

    def apply_and_transform(self: bool_circ, n: node):
        zerofind = []
        onefind = []
        other = []
        for p in n.get_parents().keys():
            if self[p].is_one():
                onefind.append(p)
            elif self[p].is_zero():
                zerofind.append(p)
            else:
                other.append(p)

        for o in onefind:
            self.remove_node_by_id(o)
        if zerofind is not []:
            for o in other:
                cop = self.add_node(node.COPY)
                self.add_edge(o, cop)
                self.remove_edge(o, n.get_id())
            for z in zerofind:
                self.remove_node_by_id(z)
            self[n].set_label(node.ZERO)
            self.add_input_id(n.get_id())
        else:
            if other is []:
                self[n].set_label(node.ONE)

    def apply_or_transform(self: bool_circ, n: node):
        zerofind, onefind, other = [], [], []
        for p in n.get_parents().keys():
            if self[p].is_one():
                onefind.append(p)
            elif self[p].is_zero():
                zerofind.append(p)
            else:
                other.append(p)

        for z in zerofind:
            self.remove_node_by_id(z)
        if onefind is not []:
            for o in other:
                cop = self.add_node(node.COPY)
                self.remove_edge(o, n.get_id())
                self.add_edge(o, cop)
            for o in onefind:
                self.remove_node_by_id(o)
            self[n].set_label(node.ONE)
            self.add_input_id(n.get_id())
        else:
            if other is []:
                self[n].set_label(node.ZERO)

    def xou(self: bool_circ, n: node):
        zerofind, onefind, other = [], [], []
        for p in n.get_parents().keys():
            if self[p].is_one():
                onefind.append(p)
            elif self[p].is_zero():
                zerofind.append(p)
            else:
                other.append(p)

        for z in zerofind:
            self.remove_node_by_id(z)
        if onefind is not []:
            for o in onefind:
                self.remove_node_by_id(o)
            self.remove_edge(n.get_id(), list(n.get_children().keys())[0])
            notnode = self.add_node(node.NOT)
            self.add_edge(n.get_id(), notnode)
            self[n].set_label(node.ONE)
        else:
            if other is []:
                self[n].set_label(node.ZERO)

    def transform(self: bool_circ):
        """apply only one transformation"""
        
        return
