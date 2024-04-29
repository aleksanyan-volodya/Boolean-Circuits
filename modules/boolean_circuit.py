from .node_class import node
from .open_digraph import open_digraph

from .boolean_circuit_mixins.parsing import BoolParser
from .boolean_circuit_mixins.evaluate import Evaluation

from math import log2

class bool_circ(open_digraph, BoolParser, Evaluation):
    def __init__(self, g: open_digraph):
        assert not g.is_cyclic(), "A boolean circuit should not be cyclic"
        inputs, outputs, nodes = g.get_info()
        super().__init__(inputs, outputs, list(nodes.values()))
        if not self.is_well_formed():
            print("/!\\ The created boolean cicuit is not well formed")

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
    def empty(cls):
        return bool_circ(open_digraph.empty())

    def save_as_dot_file(self, filename: str, verbose=False):
        inputs, outputs, _ = self.get_info()
        fmt = {
            lambda n: n.get_id() in inputs: {"fontcolor": "blue", "shape": "plaintext"},
            lambda n: n.get_id() in outputs: {"fontcolor": "red"},
            node.is_and: {"label": "&"},
            node.is_or: {"label": "|"},
            node.is_not: {"label": "~"},
            node.is_copy: {"label": "", "shape": "circle", "width": 0.2},
            node.is_zero: {"label": "0"},
            node.is_one: {"label": "1"},
            node.is_xor: {"label": "^"},
        }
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
    
    @classmethod
    def from_int(cls, k: int, n : int = 8):
        """
        k : l'entier a convertir
        n : sur combien de bit
        """
        assert (log2(k) <= n), f"Not egouth bit to code {k} on {n} bits"
        g : bool_circ = bool_circ.empty()
        for b in map(int, f"{bin(11)[2:]:0>8}"):
            nid = g.add_node(node.ONE if b else node.ZERO)
            g.add_input_id(nid)
        return g
            

        
        
