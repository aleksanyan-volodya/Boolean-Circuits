from .node_class import node
from .open_digraph import open_digraph

from .boolean_circuit_mixins.parsing import BoolParser
import random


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
    def random_bool_circ(cls, n: int, nb_inputs: int, nb_outputs: int):
        """
        TODO Docu + Tests

        Generate a random boolean circuit

        Args:
            n (int): Number of nodes in the circuit
            nb_inputs (int): Number of input nodes in the circuit
            nb_outputs (int): Number of output nodes in the circuit

        Returns:
            bool_circ: Boolean circuit object representing the generated random circuit
        """
        assert (nb_inputs >= 1 or nb_outputs >= 1), "The number of inputs/outputs must be at least 1"
        # Creating a DAG with no inputs/outputs
        bCircuit: open_digraph = super().random(n, 2, form="dag")

        for node_ in bCircuit.get_nodes():
            # Adding inputs
            if node_.get_parents() == {}:
                bCircuit.add_input_node(node_.get_id())
            # Adding outputs
            if node_.get_children() == {}:
                bCircuit.add_output_node(node_.get_id())

        nodes_ids: list[int] = bCircuit.get_interior_node_ids()
        # Adding additional output nodes if needed
        for i in range(nb_outputs - len(bCircuit.get_output_ids())):
            node_id: int = random.choice(nodes_ids)
            while bCircuit.is_output(node_id):  # Adding only inner nodes
                node_id = random.choice(nodes_ids)

            bCircuit.add_node(label='',
                              parents={node_id: 1},
                              children={})
            bCircuit.add_output_node(bCircuit.max_id())

        # Removing extra output nodes if needed
        while nb_outputs < len(bCircuit.get_output_ids()):
            node_id1: int = random.choice(bCircuit.get_output_ids())
            node_id2: int = node_id1

            while node_id2 == node_id1:
                node_id2 = random.choice(bCircuit.get_output_ids())

            node1_parents_fst = bCircuit.get_node_by_id(node_id1).get_parents().keys()[0]
            node2_parents_fst = bCircuit.get_node_by_id(node_id2).get_parents().keys()[0]
            bCircuit.add_node(label='',
                              parents={node1_parents_fst: 1, node2_parents_fst: 1},
                              children={node_id2: 1})
            bCircuit.remove_node_by_id(node_id1)

        # Create the operators
        for node in bCircuit.get_nodes():
            children_len = len(node.get_children())
            parents_len = len(node.get_parents())
            if parents_len == 1:
                if children_len == 1:
                    node.set_label('~')
                elif children_len > 1:
                    node.set_label('')
            elif parents_len > 1:
                if children_len == 1:
                    node.set_label(random.choice(['&', '|']))
                elif children_len > 1:
                    # Splitting nodes with multiple children into separate nodes
                    bCircuit.add_node(label='',
                                      parents={},
                                      children=node.get_children().copy())
                    bCircuit.remove_edges([[node.get_id(), child_id] for child_id in node.get_children().keys()])
                    node.set_label(random.choice(['&', '|']))
                    bCircuit.add_edge(node.get_id(), bCircuit.max_id())

        return bool_circ(bCircuit)
