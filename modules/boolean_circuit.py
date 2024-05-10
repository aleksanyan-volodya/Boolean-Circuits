from __future__ import annotations

from .node_class import node
from .open_digraph import open_digraph

from .boolean_circuit_mixins.parsing import BoolParser
from .boolean_circuit_mixins.evaluate import Evaluation
from .boolean_circuit_mixins.modified_random import CustomRandom
from .boolean_circuit_mixins.factory import CircuitBuilder

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from open_digraph import open_digraph
    from boolean_circuit import BoolCircuit


class BoolCircuit(open_digraph, BoolParser, Evaluation, CustomRandom,CircuitBuilder):
    def __init__(self, g: open_digraph):
        assert not g.is_cyclic(), "A boolean circuit should not be cyclic"
        inputs, outputs, nodes = g.get_info()
        super().__init__(inputs, outputs, list(nodes.values()))
        if not self.is_well_formed():
            print("/!\\ The created boolean cicuit is not well formed")

    def copy(self):
        return super().copy()

    def is_well_formed(self):
        # TODO interior node is an operator ?
        f = True
        for nid in self.get_interior_node_ids():
            if self[nid].is_copy():
                f &= len(self[nid].get_parents()) == 1
            else:
                f &= len(self[nid].get_children()) == 1
        assert f
        return f and super().is_well_formed() and not (self.is_cyclic())

    @classmethod
    def empty(cls) -> BoolCircuit:
        return BoolCircuit(open_digraph.empty())

    def save_as_dot_file(self, filename: str, verbose=False, additionnalfmt={}):
        inputs, outputs, _ = self.get_info()
        fmt = {
            lambda n: n.get_id() in inputs: {"fontcolor": "blue", "shape": "plaintext"},
            lambda n: n.get_id() in outputs: {"fontcolor": "red"},
            node.is_and: {"label": "\"&\""},
            node.is_or: {"label": "\"|\""},
            node.is_not: {"label": "\"~\""},
            node.is_copy: {"label": "\"\"", "shape": "circle", "width": 0.2},
            node.is_zero: {"label": "\"0\""},
            node.is_one: {"label": "\"1\""},
            node.is_xor: {"label": "\"^\""},
        }
        fmt.update(additionnalfmt)
        super().save_as_dot_file(filename, verbose, node_format=fmt)

    #     if not filename.endswith(".dot"):
    #         filename = filename + ".dot"
    #     print("Saving in " + filename + "...", end="")
    #     fichier = open(filename, "w")
    #     fichier.write("digraph {\n")
    #     inputs, outputs, nodes = self.get_info()
    #     def do_it(collect, color="", plaintext=True):
    #         for n in collect:
    #             nid, lab, _, _ = self[n].get_info()
    #             st_str = "\t{}[label=\"{}\"".format(nid,lab)
    #             if plaintext: st_str += ", shape=plaintext"
    #             elif color : st_str += f", color={color}"
    #             if color : st_str += f", fontcolor={color}"
    #             st_str += "];\n"
    #             fichier.write(st_str)
    #     do_it(inputs, color='blue', plaintext=True)
    #     do_it(outputs, color='red', plaintext=False)
    #     for node in nodes.values():
    #         if node.get_id() in inputs or node.get_id() in outputs :
    #             continue
    #         s = "{}[label=\"{}\", shape=circle"
    #         if node.is_copy() :
    #             s += ", width=0.2"
    #         s += "];\n"
    #         fichier.write(s.format(node.get_id(), node.get_label()))
    #     for node in nodes.values():
    #         for c in node.get_children():
    #             fichier.write("{} -> {};\n".format(node.get_id(), c))

    #     fichier.write("}\n")
    #     fichier.close()
    #     print("\033[92mSuccesfully saved\033[0m")

    def number_of_gate(self):
        from .node_class import node
        res = {
            node.AND: 0,
            node.XOR: 0,
            node.OR: 0,
            node.COPY: 0,
            node.ONE: 0,
            node.ZERO: 0,
            node.NOT: 0,
        }
        for n in self.get_interior_node_ids():
            res[self[n].get_label()] += 1
        return res

    def number_of_edge(self):
        from .node_class import node
        res = 0
        for n in self.get_nodes():
            res += sum(n.get_children().values())
        return res
