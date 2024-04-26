from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ..boolean_circuit import bool_circ
    from ..node_class import node


class Evaluation():
    def transform(self: bool_circ):
        """apply only one transformation"""
        def getParent(n: node) -> node: return list(n.get_parents().keys())[0]
        def getChild(n: node) -> node: return list(n.get_children().keys())[0]

        def cop(n:node): # the node is COPY
            # TODO compress
            P : int = getParent(n)
            C = self[n].get_children().keys()
            if (self[P].is_zero()) :
                for c in C:
                    inp = self.add_node(node.ZERO)
                    self.add_input_id(inp)
                    self.add_edge(inp, c)
                    
                self.remove_node_by_id(P)
                self.remove_node_by_id(n.get_id())
            if (self[P].is_one()) :
                for c in C:
                    inp = self.add_node(node.ONE)
                    self.add_input_id(inp)
                    self.add_edge(inp, c)
                    
                self.remove_node_by_id(P)
                self.remove_node_by_id(n.get_id())
                
        def no(n:node): # the node is NOT
            # TODO compress
            P : int = getParent(n)
            if (self[P].is_one()):
                n.set_labelnode(node.ZERO)
                self.remove_node_by_id(P)
            if (self[P].is_one()):
                n.set_labelnode(node.ONE)
                self.remove_node_by_id(P)
                
        def et(n:node):
            zerofind = False
            onefind = False
            for p in n.get_parents().keys().copy():
                 
                
        return
