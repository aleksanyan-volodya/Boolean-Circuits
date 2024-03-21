
from __future__ import annotations
from typing import TYPE_CHECKING, Dict, List

if TYPE_CHECKING:
    from .open_digraph import open_digraph
    from .node_class import node


def extract_sub_graph(self: open_digraph, connected):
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


        from .open_digraph import open_digraph #dangerous lol

        # Final result
        digraphs: List[open_digraph] = []
        for connexion_nodes in digraphs_nodes.values():
            digraphs.append(
                open_digraph(connexion_nodes[0],
                             connexion_nodes[1],
                             connexion_nodes[2]))

        return digraphs
    