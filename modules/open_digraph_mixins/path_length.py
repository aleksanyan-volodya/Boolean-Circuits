from __future__ import annotations

from typing import TYPE_CHECKING, Dict, List, Set, Tuple

if TYPE_CHECKING:
    from ..open_digraph import open_digraph


class Lengths:
    def Dijkstra(self: open_digraph, src: int, tgt: int | None = None, direction: int | None = None) -> Tuple[Dict[int, int], Dict[int, int]]:
        """
        Searches shortest distances to other nodes in the graph and the previous node in paths for each node starting from the src node id
        if tgt node id is not None, then the algorithms stops as soon as it hits the target node

        Parameters:
        <src> (int): The source node id
        [tgt] (int|None): The target node id
            Default is None
        [direction] (int|None): The direction on which the algorithme will work
            if direction is set to -1, then only looks for parents
            if direction is set to 1, then only looks for children
            if direction is set to None, then looks both ways
            Default is None

        Returns:
        Tuple[dist, prev]: Tuple composed of dist and prev
        if tgt is not specified then
            - dist (Dict[int, int]): Dictionary containing the shortest distances from the source node to each node
            - prev (Dict[int, int]): Dictionary containing the previous node in the shortest path for each node
        else
            - dist (Dict[int, int]): Dictionary containing the shortest distances from the source node all seen nodes
            - prev (Dict[int, int]): Dictionary containing the previous node in the shortest path for each node seen
        """
        assert (direction == None or direction == 1 or direction == -
                1), "The only accepted valeus for direction are None/1/-1"
        assert (src in self), "The sourc node has to be in the graph"
        if tgt != None:
            assert (tgt in self), "The target has to be in the graph"

        Q: List[int] = [src]
        dist: Dict[int, int] = {src: 0}
        prev: Dict[int, int] = {}
        neighbours: Set[int]
        current_node: int = src

        while Q != []:
            current_node = min(Q, key=lambda q: dist[q])
            Q.remove(current_node)

            # Determine neighbors based on direction
            if direction == 1:
                neighbours = set(self.get_node_by_id(
                    current_node).get_children().keys())
            elif direction == -1:
                neighbours = set(self.get_node_by_id(
                    current_node).get_parents().keys())
            elif direction == None:
                neighbours = set(self.get_node_by_id(
                    current_node).get_parents().keys())
                neighbours |= set(self.get_node_by_id(
                    current_node).get_children().keys())

            # Update distances and previous nodes
            for neighbour in neighbours:
                if neighbour not in dist:
                    Q.append(neighbour)
                if (neighbour not in dist) or (dist[neighbour] > dist[current_node]):
                    dist[neighbour] = dist[current_node] + 1
                    prev[neighbour] = current_node

                # If target node is found, return the result
                if neighbour == tgt:
                    return dist, prev
        return dist, prev

    def shortest_path(self: open_digraph, src: int, tgt: int, direction: int | None = None) -> Dict[int, int]:
        """
        Searches the shortest path from src node id to tgt node id

        Parameters:
        <src> (int): The source node id
        <tgt> (int): The target node id
        [direction] (int|None): The direction on which the algorithm will work
            if direction is set to 1, then only looks for parents
            if direction is set to -1, then only looks for children
            if direction is set to None, then looks both ways
            Default is None

        Returns:
        Dict[int, int]: Dictionary associating for each node id in the path its next node id
        """
        dist, prev = self.Dijkstra(src, tgt, direction)
        Q: Dict[int, int] = {prev[tgt]: tgt}

        while dist[tgt] > 1:
            tgt = prev[tgt]
            dist, prev = self.Dijkstra(src, tgt, direction)
            Q[prev[tgt]] = tgt
        return Q

    def commun_ancestors(self, src: int, tgt: int) -> Dict[int, Tuple[int, int]]:
        """
        Searches all the commun ancestors of src and tgt nodes
        For every commun ancestor node, it searches the distance from src and target

        Parameters:
        <src> (int): The source node id
        <tgt> (int): The target node id

        Returns:
        Dict[int, distances]: Dictionary associating to each commun ancestor the distances
            - distances (Tuple[int, int]): Tuple containing the distance from key node to source and from key node to target
        """
        acestors_src: Dict[int, int] = self.Dijkstra(src, direction=-1)
        acestors_tgt: Dict[int, int] = self.Dijkstra(tgt, direction=-1)

        common_ancestors: List[int] = list(set(acestors_src[1].keys()).intersection(set(acestors_src[1].keys())))

        return {key: (acestors_src[0][key], acestors_tgt[0][key]) for key in common_ancestors}

    def depth(self: open_digraph) -> int:
        """
        Returns the depth of the graph.
        """
        # number of sets in topo sort
        return self.graph_depth()

    def longest_path(self: open_digraph, u: int, v: int) -> Dict[int:int]:
        """
        Finds the longest path between two nodes.

        Note:
            assuming we have a

        Args:
            u (int): The starting node of the path.
            v (int): The end node of the path.

        Returns:
            Dict[int, int]: A dictionary containing the distances from each node in the path to the starting node
            or int idk
        Example :
            if the path is 4->5->8->2 then {4:5,5:8,8:2}
        """
        # already in topo sort?
        # assert not self.is_cyclic()
        nodeu, nodev = self[u], self[v]
        self.maximum_path_and_distance(nodeu, nodev)
