from .node_class import node
from .open_digraph import open_digraph

from .boolean_circuit_mixins.parsing import BoolParser


class bool_circ(open_digraph, BoolParser):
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
        # assert f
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
    def adder(cls, n):
        if n == 0:
            g=bool_circ.empty()
            for _ in range(14):
                g.add_node()
            edges = [(0,5), (0,2), (1,2), (1,5), (2, 3), (3,6), (3,7),(4,6),(4,7),(5,8),(6,8),
                     (9,0), (10,1), (11,4),(7,12), (8,13)]
            g.add_edges(edges)
            g.set_inputs([9,10,11])
            g.set_outputs([12,13])
            g[2].set_label(node.XOR)
            g[5].set_label(node.AND)
            g[6].set_label(node.AND)
            g[7].set_label(node.XOR)
            g[8].set_label(node.OR)
            
            g[9].set_label(f"a")
            g[10].set_label(f"b")
            g[11].set_label(f"c")
            g[12].set_label(f"c'")
            g[13].set_label(f"r")

            return g
        else :
            gn : bool_circ = bool_circ.adder(n-1)
            gncop : bool_circ = gn.copy()
            
            agn : node = None
            bgn : node = None
            cgn : node = None
            cpgn : node = None
            rgn : node = None
            agncop : node = None
            bgncop : node = None
            cgncop : node = None
            cpgncop : node = None
            rgncop : node  = None
            for n in gn.get_input_ids():
                n = gn[n]
                if n.get_label() == "a":
                    agn = n
                if n.get_label() == "b":
                    bgn = n
                if n.get_label() == "c":
                    cgn = n
            for n in gn.get_output_ids():
                n = gn[n]
                if n.get_label() == "c'":
                    cpgn = n
                if n.get_label() == "r":
                    rgn = n
            
            for n in gncop.get_input_ids():
                n = gncop[n]
                if n.get_label() == "a":
                    agncop = n
                if n.get_label() == "b":
                    bgncop = n
                if n.get_label() == "c":
                    cgncop = n
            for n in gncop.get_output_ids():
                n = gncop[n]
                if n.get_label() == "c'":
                    cpgncop = n
                if n.get_label() == "r":
                    rgncop = n
            
            gn.iparallel(gncop)
            bgnchild = list(bgn.get_children().keys())[0]
            agncopchild = list(agncop.get_children().keys())[0]
            
            cpgncopparent = list(cpgncop.get_parents().keys())[0]
            cgnchild = list(cgn.get_children().keys())[0]
            
            # inputs
            gn.remove_edge(bgn.get_id(), bgnchild)
            gn.remove_edge(agncop.get_id(), agncopchild)
            gn.add_edge(bgn.get_id(), agncopchild)
            gn.add_edge(agncop.get_id(), bgnchild)
            
            # mid carry
            gn.remove_edge(cpgncopparent, cpgncop.get_id())
            gn.remove_edge(cgn.get_id(), cgnchild)
            gn.add_edge(cpgncopparent, cgnchild)
            gn.remove_node_by_id(cpgncop.get_id())
            gn.remove_node_by_id(cgn.get_id())
            
            return gn
            
            
            
            
