from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ..open_digraph import open_digraph


class Parallelize:
    def iparallel(self: open_digraph, g: open_digraph) -> open_digraph:
        """
        Creates a parallel composition of two directed graphs.
        The resulting graph contains all the nodes and edges of both input graphs.
        :g: The graph to compose in parallel with the current graph.
        The composed graph, which is stored in the current instance.
        """
        if g.is_empty():
            return self
        M1: int = self.max_id()
        M2: int = g.max_id()
        if M1 > M2:
            Max: int = M1
            Min: int = g.min_id()
        else:
            Max: int = M2
            Min: int = self.min_id()
        # Shift all ids of self so there is no conflict
        self.shift_indices(Max-Min+1)
        # self will not share the nodes of g
        self.get_id_node_map().update(g.get_id_node_map().copy())
        self.get_input_ids().extend(g.get_input_ids().copy())
        self.get_output_ids().extend(g.get_output_ids().copy())
        return self

    @classmethod
    def parallel(cls, g1: open_digraph, g2: open_digraph) -> open_digraph:
        """
        Creates a parallel composition of two directed graphs.
        g1: The first graph to compose in parallel.
        g2: The second graph to compose in parallel.
        returns the composed graph resulting from the parallel composition of g1 and g2.
        """
        return g1.copy().iparallel(g2)


class Compose:
    def icompose(self: open_digraph, f1: open_digraph):
        """
        Composes the current directed graph with another graph.

        The resulting graph is stored in the current instance.

        :f1: The graph to compose with the current graph.

        The composed graph, which is stored in the current instance.

        Notes:
           - The composition is performed by connecting the outputs of the current graph to the inputs
             of the other graph, preserving the connections between the nodes.
           - The IDs of the nodes in the composed graph are shifted to avoid conflicts between the
             IDs of the two graphs.
        """
        # so f1is not modified
        f = f1.copy()

        M1: int = self.max_id()
        M2: int = f.max_id()

        if M1 > M2:
            Max: int = M1
            Min: int = f.min_id()
        else:
            Max: int = M2
            Min: int = self.min_id()

        inputs = self.get_input_ids().copy()
        outputs = f.get_output_ids().copy()
        assert len(inputs) == len(
            outputs), "The graph must have the same amount of inputs as the other's outputs"

        # Shift all ids of self so there is no conflict
        self.shift_indices(Max-Min+1)
        self.get_id_node_map().update(f.get_id_node_map())

        if self.is_identity():
            # cannot do self = ...
            self.set_inputs(f.get_input_ids())
            self.set_outputs(f.get_output_ids())
            self.set_nodes(f.get_id_node_map())
            return self
        if f.is_identity():
            return self

        inputs = self.get_input_ids().copy()
        outputs = f.get_output_ids().copy()

        # parent to child directly
        for inp, outp in zip(inputs, outputs):
            parents = list(self.get_node_by_id(outp).get_parents().keys())
            children = list(self.get_node_by_id(inp).get_children().keys())

            self.remove_node_by_id(inp)
            # self.remove_input_id(inp)
            self.remove_node_by_id(outp)
            self.add_edge(parents[0], children[0])
            # self.add_edge(parents[0], inp)
        self.set_inputs(f.get_input_ids())
        return self

    @classmethod
    def compose(cls: open_digraph, f1: open_digraph, f2: open_digraph):
        """
        Composes two directed graphs.

        f1: The first graph to compose.
        f2: The second graph to compose.

        returns: The composed graph resulting from the composition of f1 and f2.
        """
        return f1.copy().icompose(f2)
