from __future__ import annotations

from typing import TYPE_CHECKING, Dict, List, Tuple

if TYPE_CHECKING:
    from ..node_class import node
    from ..open_digraph import open_digraph


class ExtractSubGraph:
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

        from ..open_digraph import open_digraph  # dangerous lol

        # Final result
        digraphs: List[open_digraph] = []
        for connexion_nodes in digraphs_nodes.values():
            digraphs.append(
                open_digraph(connexion_nodes[0],
                             connexion_nodes[1],
                             connexion_nodes[2]))

        return digraphs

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
        componant_id = {
            k: id_usesed_for_componant_id[v] for k, v in componant_id.items()}

        return (count, componant_id)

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
        componant_id = {
            k: id_usesed_for_componant_id[v] for k, v in componant_id.items()}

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
