from __future__ import annotations

from .node_class import node
from .open_digraph import open_digraph

from .boolean_circuit_mixins.parsing import BoolParser
from .boolean_circuit_mixins.evaluate import Evaluation

from math import log2


class BoolCircuit(open_digraph, BoolParser, Evaluation):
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

    @classmethod
    def from_int(cls, k: int, n: int = 8) -> BoolCircuit:
        """
        k : l'entier a convertir
        n : sur combien de bit
        """
        assert (log2(k) <= n), f"Not egouth bit to code {k} on {n} bits"
        g: BoolCircuit = BoolCircuit.empty()
        for b in map(int, f"{bin(11)[2:]:0>8}"):
            nid = g.add_node(node.ONE if b else node.ZERO)
            g.add_input_id(nid)
        return g

    @classmethod
    def adder(cls, n) -> BoolCircuit:
        if n == 0:
            # also g, _ = bool_circ.parse("(((a_1)&(b_1))|(((a_1)^(b_1))&(c)))", "(((a_1)^(b_1))^(c))")
            g = BoolCircuit.empty()
            for _ in range(14):
                g.add_node()
            edges = [(0, 5), (0, 2), (1, 2), (1, 5), (2, 3), (3, 6), (3, 7), (4, 6), (4, 7), (5, 8), (6, 8),
                     (9, 0), (10, 1), (11, 4), (7, 12), (8, 13)]
            g.add_edges(edges)
            g.set_inputs([9, 10, 11])
            g.set_outputs([12, 13])
            g[2].set_label(node.XOR)
            g[5].set_label(node.AND)
            g[6].set_label(node.AND)
            g[7].set_label(node.XOR)
            g[8].set_label(node.OR)

            g[9].set_label(f"a1")
            g[10].set_label(f"b1")
            g[11].set_label(f"c")
            g[12].set_label(f"r1")
            g[13].set_label(f"c'")

            return g
        else:
            gn: BoolCircuit = BoolCircuit.adder(n - 1)  # left
            gncop: BoolCircuit = gn.copy()  # right

            cright = None
            cleft = None
            for out in gncop.get_output_ids():
                if gncop[out].get_label() == "c'":
                    cright = gncop[out]

            for inp in gn.get_input_ids():
                if gn[inp].get_label() == "c":
                    cleft = gn[inp]

            refs = {}
            off = 2**(n-1)
            for inp in gn.get_input_ids():
                lab = gn[inp].get_label()
                if 'c' not in lab:
                    r = int(lab[1:])
                    gn[inp].set_label(lab[:1] + str(r+off))
                    refs[gn[inp].get_label()] = gn[inp]

            for out in gn.get_output_ids():
                lab = gn[out].get_label()
                if 'c' not in lab:
                    r = int(lab[1:])
                    gn[out].set_label(lab[:1] + str(r+off))
                    refs[gn[out].get_label()] = gn[out]

            for inp in gncop.get_input_ids():
                lab = gncop[inp].get_label()
                refs[lab] = gncop[inp]

            for out in gncop.get_output_ids():
                lab = gncop[out].get_label()
                refs[lab] = gncop[out]

            gn.iparallel(gncop)
            outpfout = list(cright.get_parents())[0]
            impfut = list(cleft.get_children())[0]

            gn.add_edge(outpfout, impfut)

            gn.remove_node_by_id(cright.get_id())
            gn.remove_node_by_id(cleft.get_id())
            return gn

    @classmethod
    def half_adder(cls, n: int) -> BoolCircuit:
        from .node_class import node
        g = cls.adder(n)
        inps = {g[n].get_label(): g[n] for n in g.get_input_ids()}
        inps['c'].set_label(node.ZERO)  # thats a reference
        g.evaluate()
        return g

    @classmethod
    def encoder(cls) -> BoolCircuit:
        """
        Creates a Hamming encoder for 2^n-n-1 bits message using 2^n-1 bits (n=3 : 7->4)
        """
        res : BoolCircuit = cls.parse(
            "((x0)^(x1))^(x3)",
            "((x0)^(x2))^(x3)",
            "(x0)",
            "((x1)^(x2))^(x3)",
            "(x1)",
            "(x2)",
            "(x3)"
        )
        res.evaluate() # simplify the circuit
        return res

    @classmethod
    def decoder(cls) -> BoolCircuit:
        """
        Creates a Hamming decoder for 2^n-n-1 bits message using 2^n-1 bits (n=3 : 4->7)
        """

        x0: str = "((x0)^(x2))^((x4)^(x6))"
        x1: str = "((x1)^(x2))^((x5)^(x6))"
        x3: str = "((x3)^(x4))^((x5)^(x6))"
        res = cls.parse(
            f"((({x0})&({x1}))&(~({x3})))^(x2)",
            f"((({x0})&(~({x1})))&({x3}))^(x4)",
            f"(((~({x0}))&({x1}))&({x3}))^(x5)",
            f"((({x0})&({x1}))&({x3}))^(x6)"
        )
        res.evaluate() # simplify the circuit
        return res
