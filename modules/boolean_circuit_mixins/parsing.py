from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ..boolean_circuit import bool_circ


class BoolParser:

    @classmethod
    def parse(cls, *graphs_strs: str) -> bool_circ:
        from ..boolean_circuit import bool_circ
        from ..node_class import node
        g: bool_circ = bool_circ.empty()
        hasNoParent = lambda nid : len(g[nid].get_parents()) == 0
        # only inputs are named
        known_name = {}
        for graphs_str in graphs_strs:
            current_id = g.add_node("")
            g.add_output_id(current_id)
            s2 = ""
            for ch in graphs_str:
                current_node_ref = g[current_id]
                if ch == ' ':
                    continue

                elif ch == '(':
                    # new expression so going "up"
                    # like A&B ~ A&(C&D)
                    # we need a DAG for (C&D) where the out is "B"
                    newLabel = current_node_ref.get_label() + s2
                    current_node_ref.set_label(newLabel)
                    
                    parent_node = g.add_node('')
                    g.add_edge(parent_node, current_id)
                    current_id = parent_node
                    s2 = ''

                elif ch == ')':
                    # closing expression
                    # like A&D ~ (B&C)&D
                    # we have a DAG for (B&C) where the out is "A"
                    # Since we are creating from the end, we just need the pre created child
                    newLabel = current_node_ref.get_label() + s2
                    current_node_ref.set_label(newLabel)
                    if hasNoParent(current_id): # then its an input
                        g.add_input_id(current_id)
                        if s2 not in known_name:
                            known_name[s2] = []
                        known_name[s2].append(current_id)
                        
                    # TODO custom node class for node ?
                    # Cause boolean nodes should only have one child
                    current_node_child_id = list(current_node_ref.get_children().keys())[0]
                    newcurr = current_node_child_id
                    current_id = newcurr
                    s2 = ''

                else:
                    s2 += ch

        # Fusion of inputs
        for _, lidin in known_name.items():
            copynode = g.add_node(node.COPY)
            first = True
            for idin in lidin:
                itschild = list(g[idin].get_children())[0]
                if not first:
                    g.remove_node_by_id(idin)
                else:
                    g.remove_edge(idin, itschild)
                    g.add_edge(idin, copynode)
                g.add_edge(copynode, itschild)
                first = False

        # outpuiting outputs from Output to labelOut -> output
        outputs = g.get_output_ids().copy()
        for i, idout in enumerate(outputs):
            g.remove_output_id(idout)
            newid = g.add_node(f"o_{i}")
            g.add_edge(idout, newid)
            g.add_output_id(newid)

        return g, list(known_name.keys())
