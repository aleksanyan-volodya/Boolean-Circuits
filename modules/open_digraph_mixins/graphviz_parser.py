from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ..open_digraph import open_digraph

import re
import warnings


class FromDot:

    @classmethod
    def from_dot_file(cls, dotfilename: str) -> open_digraph:
        """
        which reads a .dot file and creates an open_digraph from it
        """
        assert (dotfilename.endswith('.dot'))
        # not eof
        def is_empty_line(l): return l.strip() == "" and l.endswith("\n")
        def is_comment(l): return l.strip().startswith('//')
        # End Of File
        def is_eof(l): return not is_empty_line(l) and not l

        def next_line(f):
            l: str = f.readline()
            while is_comment(l) or is_empty_line(l) or l.strip() == "}":
                l: str = f.readline()
            return None if is_eof(l) else l.strip()

        regex_edge = r'(\w+)\s*->\s*((?:\w+\s*,\s*)*\w+)'
        regex_node_declaration = r'\b(\w+)\b(?:.*label="([^"]*)")?'

        # stores as "token"/string litteral as it is in the file (with label)
        node_of_graph = []
        edges_of_graph = []
        # TODO Linked list ?

        file = open(dotfilename, 'r')
        first_line = next_line(file)
        assert ("digraph" in first_line)
        # extract information
        for line in iter(lambda: next_line(file), None):
            if '->' in line:  # expect edge ex: A -> B
                couple = re.findall(regex_edge, line)[0]
                source, targets = couple[0], couple[1].split(', ')
                for tgt in targets:
                    edges_of_graph.append((source, tgt))
            else:  # expect node declaration ex: A[label="A"]
                label_match = re.search(regex_node_declaration, line)
                if not label_match:
                    warnings.warn("could not read line: {}".format(line))
                    continue
                node, label = label_match.groups()
                node_details = (node, label if label else "")
                node_of_graph.append(node_details)
        file.close()
        # useless but we love it
        node_of_graph = sorted(node_of_graph, key=lambda x: x[0])

        from ..open_digraph import open_digraph

        # building the graph
        g = open_digraph.empty()
        litid_id = dict()
        for (litteral_id, label) in node_of_graph:
            if litteral_id == 'start' or litteral_id == 'end':
                continue
            new_id = g.add_node(label=label)
            litid_id[litteral_id] = new_id

        # convert lit ids into graph's ids of edges
        n = len(edges_of_graph)
        # cannot modify tuple in place
        edges_graph_id = [None] * n
        while edges_of_graph:
            e = edges_of_graph.pop()
            n -= 1
            s, t = e
            if s != 'start':
                s = litid_id[s]
            if t != 'end':
                t = litid_id[t]
            edges_graph_id[n] = (s, t)

        for c in edges_graph_id:
            if c[0] == 'start':
                g.add_input_id(c[1])
            elif c[1] == 'end':
                g.add_output_id(c[0])
            else:
                g.add_edge(c[0], c[1])
        return g
