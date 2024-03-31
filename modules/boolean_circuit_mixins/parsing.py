from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ..boolean_circuit import bool_circ


class BoolParser :
    
    @classmethod
    def parse(cls, s:str) -> bool_circ:
        from ..boolean_circuit import bool_circ
        g : bool_circ = bool_circ.empty()
        current_id = g.add_node("")
        g.add_output_id(current_id)
        s2 = ""
        known_node = {}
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
                # TODO custom node class for node ?
                # Cause boolean nodes should only have one child
                newcurr = list(g[current_id].get_children().keys())[0]
                current_id = newcurr
                s2 = ''
            else :
                s2 += ch
        return g


