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
            return True
        if (self[P].is_one()):
            for c in C:
                inp = self.add_node(node.ONE)
                self.add_input_id(inp)
                self.add_edge(inp, c)

            self.remove_node_by_id(P)
            self.remove_node_by_id(n.get_id())
            return True
        return False

    def apply_no_transform(self: bool_circ, n: node):  # the node is NOT
        # TODO compress
        P: int = list(n.get_parents().keys())[0]
        if (self[P].is_one()):
            n.set_labelnode(node.ZERO)
            self.add_input_id(n.get_id())
            self.remove_node_by_id(P)
            return True
        if (self[P].is_zero()):
            n.set_labelnode(node.ONE)
            self.add_input_id(n.get_id())
            self.remove_node_by_id(P)
            return True
        return False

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
            return True
            
        if zerofind is not []:
            for o in other:
                cop = self.add_node(node.COPY)
                self.add_edge(o, cop)
                self.remove_edge(o, n.get_id())
            for z in zerofind:
                self.remove_node_by_id(z)
            self[n].set_label(node.ZERO)
            self.add_input_id(n.get_id())
            return True
        elif other is []:
            self[n].set_label(node.ONE)
            return True
        return False
        
            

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
            return True
        if onefind is not []:
            for o in other:
                cop = self.add_node(node.COPY)
                self.remove_edge(o, n.get_id())
                self.add_edge(o, cop)
            for o in onefind:
                self.remove_node_by_id(o)
            self[n].set_label(node.ONE)
            self.add_input_id(n.get_id())
            return True
        elif other is []:
            self[n].set_label(node.ZERO)
            return True
        return False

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
            return True
        if onefind is not []:
            for o in onefind:
                self.remove_node_by_id(o)
            self.remove_edge(n.get_id(), list(n.get_children().keys())[0])
            notnode = self.add_node(node.NOT)
            self.add_edge(n.get_id(), notnode)
            self[n].set_label(node.ONE)
            return True
        elif other is []:
            self[n].set_label(node.ZERO)
            return True
        return False



    def transform(self: bool_circ):
        """apply only one transformation"""
        trans = True
        while trans :
            trans = False
            for noden in self.get_nodes():
                if noden.is_one():
                    continue
                elif noden.is_zero():
                    continue
                elif noden.is_copy():
                    self.apply_copy_transform(noden)
                    trans = True
                    break;
                elif noden.is_not():
                    self.apply_no_transform(noden)
                    trans = True
                    break;
                elif noden.is_and():
                    self.apply_and_transform(noden)
                    trans = True
                    break;
                elif noden.is_or():
                    self.apply_or_transform(noden)
                    trans = True
                    break;
                elif noden.is_xor():
                    self.xou(noden)
                    trans = True
                    break;
            input()
                
                    
        
        
