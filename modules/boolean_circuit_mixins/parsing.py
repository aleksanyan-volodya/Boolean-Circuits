from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ..boolean_circuit import bool_circ


class BoolParser :
    
    @classmethod
    def parse(cls, *ss:str) -> bool_circ:
        from ..boolean_circuit import bool_circ
        from ..node_class import node
        g : bool_circ = bool_circ.empty()
        
        
        known_node = {}
        for s in ss :

            current_id = g.add_node("")
            g.add_output_id(current_id)
            s2 = ""
            for ch in s:
                if ch == ' ':
                    continue
                elif ch == '(':
                    old = g[current_id].get_label()
                    g[current_id].set_label(old+s2)
                    # known_node[old+s2] = current_id
                    parent_node = g.add_node('')
                    g += parent_node, current_id 
                    # g[current_id].add_parent_id(parent_node)
                    current_id = parent_node
                    s2 = ''
                elif ch == ')':
                    old = g[current_id].get_label()
                    g[current_id].set_label(old+s2)
                    if len(g[current_id].get_parents()) == 0:
                        g.add_input_id(current_id)
                        if s2 not in known_node :
                            known_node[s2] = []
                        known_node[s2].append(current_id)
                    # TODO custom node class for node ?
                    # Cause boolean nodes should only have one child
                    newcurr = list(g[current_id].get_children().keys())[0]
                    current_id = newcurr
                    s2 = ''
                else :
                    s2 += ch

        for _, lidin in known_node.items():
            copynode = g.add_node(node.COPY)
            first = True
            for idin in lidin :
                itschild = list(g[idin].get_children())[0]
                if not first :
                    g.remove_node_by_id(idin)
                else :
                    g.remove_edge(idin, itschild)
                    g.add_edge(idin, copynode)
                g.add_edge(copynode, itschild)
                first = False
        outputs = g.get_output_ids().copy()
        for i,idout in enumerate(outputs):
            g.remove_output_id(idout)
            newid = g.add_node(f"o_{i}")
            g.add_edge(idout, newid)
            g.add_output_id(newid)
            
            
        return g, list(known_node.keys())


