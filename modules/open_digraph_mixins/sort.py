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
        ...
