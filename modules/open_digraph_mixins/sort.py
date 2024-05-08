from __future__ import annotations

from typing import TYPE_CHECKING, List, Set

if TYPE_CHECKING:
    from ..open_digraph import open_digraph


class TopoSort:
    # inplace or not ?
    def topo_sort(self: open_digraph) -> List[Set]:
        """
        Topologically sorts the graph nodes.

        Note:
            requires a directed acyclic graph (DAG)

        Returns:
            None: If sorting is done in place
            open_digraph: The sorted graph

        Raises:
            Runtime error if graph is cyclic
        """
        # might be cheating ?
        # assert not self.is_cyclic()
        truc, i = None, 0

        topo = []
        cop = self.copy()
        while len(cop.get_interior_node_ids()) > 0:
            if truc == len(cop.get_interior_node_ids()): i += 1
            else: truc = len(cop.get_interior_node_ids())
            if i >= 100: raise RuntimeError("a bit long isnt it ?")

            co_leaves = set([cop.get_node_by_id(id) for id in cop.get_interior_node_ids(
            ) if len(cop.get_node_by_id(id).get_parents()) == 0])
            if len(co_leaves) > 0:
                topo.append(co_leaves)
            else : # in this case there are no co_leaves but the graph is non-empty !
                raise RuntimeError("The Graph is cyclic ! (no topological ordering possible) ")
            cop.remove_nodes_by_ids(co_leaves) # we remove the leaves that we added to the topological sort (unless it would be an infinite loop)
        return topo

    def node_depth(self: open_digraph, node_id: int) -> int:
        """
        Returns the depth of a given node in a graph
        """
        node = self.get_node_by_id(node_id)
        for i, co_leaves in enumerate(self.topo_sort()):
            if node in co_leaves:
                return i
        # If nothing is returned yet,  the node is an output/input !
        raise RuntimeError(
            "The given node is an output/input (can't have a depth) ")

    def graph_depth(self: open_digraph) -> int:
        return len(self.topo_sort())

    def maximum_path_and_distance(self: open_digraph, u_id: int, v_id: int):
        """


        Returns : 
        a tuple consisting of firstly the max distance between u and v,  
        and secondly of the dictionnary representing the longest path between u and v
        """
        u, v = self.get_node_by_id(u_id), self.get_node_by_id(v_id)
        u_set_index = self.node_depth(u)
        if u_set_index == self.graph_depth():
            # there is NO path possible,
            raise RuntimeError(
                f"No path possible from the node {u_id} to the node {v_id}")
        # Initialize distance and predecessor dictionaries
        dist = {child: int(child in u.get_children().keys())
                for child in self.get_nodes()}
        prev = {}
        for co_leave in self.topo_sort()[(u_set_index+1):]:
            for w in co_leave:
                if w == v:
                    # if we reached the right node, we can stop
                    return dist[v], prev

                w_parents = [self.get_node_by_id(id)
                             for id in w.get_parents().keys()]
                if len(w_parents) > 0:
                    parents_to_check = [
                        p for p in w.get_parents().keys() if p in dist]
                    if len(parents_to_check) > 0:
                        max_parent, max_parent_dist = None, -1
                        for parent in parents_to_check:
                            if dist[parent] >= max_parent_dist:
                                max_parent = parent
                                max_parent_dist = dist[parent]
                        dist[w] = max_parent_dist + 1
                        prev[w] = max_parent

        # this means we didn't find a path from u to v, since we checked every node "after" u thantks to the topological sort
        raise RuntimeError(f"No path found from node {u_id} to node {v_id}")
