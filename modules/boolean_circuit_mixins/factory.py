from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ..open_digraph import open_digraph
    from ..boolean_circuit import BoolCircuit
    from ..node_class import node

from math import log2


class CircuitBuilder():
    @classmethod
    def random_bool_circ(cls: BoolCircuit, n: int, nb_inputs: int, nb_outputs: int) -> BoolCircuit:
        """
        Generate a random boolean circuit

        Args:
            n (int): Number of nodes in the circuit
            nb_inputs (int): Number of input nodes in the circuit
            nb_outputs (int): Number of output nodes in the circuit

        Returns:
            bool_circ: Boolean circuit object representing the generated random circuit
        """
        assert (nb_inputs >= 1 or nb_outputs >=
                1), "The number of inputs/outputs must be at least 1"
        import random
        from ..node_class import node
        # Creating a DAG with no inputs/outputs
        bCircuit: open_digraph = super().random(n, 1, form="loop-free DAG")

        countinput = 0
        countoutput = 0

        nodes_ids: list[int] = bCircuit.get_interior_node_ids()
        # Adding additional output nodes if needed
        # for i in range(nb_outputs - len(bCircuit.get_output_ids())):
        #     node_id: int = random.choice(nodes_ids)
        #     while bCircuit.is_output(node_id):  # Adding only inner nodes
        #         node_id = random.choice(nodes_ids)

        #     bCircuit.add_node(label=f"M",
        #                       parents={node_id: 1},
        #                       children={})
        #     bCircuit.add_output_node(bCircuit.max_id())

        # # Removing extra output nodes if needed
        # while nb_outputs < len(bCircuit.get_output_ids()):
        #     node_id1: int = random.choice(bCircuit.get_output_ids())
        #     node_id2: int = node_id1

        #     while node_id2 == node_id1:
        #         node_id2 = random.choice(bCircuit.get_output_ids())

        #     node1_parents_fst = bCircuit.get_node_by_id(node_id1).get_parents().keys()[0]
        #     node2_parents_fst = bCircuit.get_node_by_id(node_id2).get_parents().keys()[0]
        #     bCircuit.add_node(label='P',
        #                       parents={node1_parents_fst: 1, node2_parents_fst: 1},
        #                       children={node_id2: 1})
        #     bCircuit.remove_node_by_id(node_id1)

        # Create the operators
        for no in bCircuit.get_nodes():
            children_len = len(no.getlistchildmul())
            parents_len = len(no.getlistparentmul())
            if parents_len == 1:
                if children_len <= 1:
                    no.set_label(node.NOT)
                elif children_len > 1:
                    no.set_label(node.COPY)
            elif parents_len > 1:
                if children_len <= 1:
                    no.set_label(random.choice([node.AND, node.OR]))
                elif children_len > 1:
                    # Splitting nodes with multiple children into separate nodes
                    newcop = bCircuit.add_node(node.COPY)
                    for c in no.get_children().copy().keys():
                        bCircuit.add_edge(newcop, c)
                        bCircuit.remove_edge(no.get_id(), c)
                    bCircuit.add_edge(no.get_id(), newcop)
                    no.set_label(random.choice([node.AND, node.OR]))
                    # pass
                    # bCircuit.add_edge(n.get_id(), bCircuit.max_id())

        for no in bCircuit.get_nodes():
            # Adding inputs
            if no.get_parents() == {}:
                newinp = bCircuit.add_input_node(no.get_id())
                no.set_label(node.COPY)
                bCircuit[newinp].set_label(f"x{countinput}")
                countinput += 1
            # Adding outputs
            if no.get_children() == {}:
                newout = bCircuit.add_output_node(no.get_id())
                bCircuit[newout].set_label(f"o{countoutput}")
                countoutput += 1

        return BoolCircuit(bCircuit)

    @classmethod
    def from_int(cls, k: int, n: int = 8) -> BoolCircuit:
        """
        k : l'entier a convertir
        n : sur combien de bit
        """
        assert (log2(k) <= n), f"Not egouth bit to code {k} on {n} bits"
        from ..node_class import node
        from ..boolean_circuit import BoolCircuit
        g: BoolCircuit = BoolCircuit.empty()
        for b in map(int, f"{bin(11)[2:]:0>8}"):
            nid = g.add_node(node.ONE if b else node.ZERO)
            g.add_input_id(nid)
        return g

    @classmethod
    def adder(cls, n) -> BoolCircuit:
        from ..node_class import node
        from ..boolean_circuit import BoolCircuit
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
        from ..node_class import node
        g = cls.adder(n)
        inps = {g[n].get_label(): g[n] for n in g.get_input_ids()}
        inps['c'].set_label(node.ZERO)  # thats a reference
        g.evaluate()
        return g

    # Bonus Question. Carry Lookahead adder
    @classmethod
    def carry_lookahead(cls, n: int) -> BoolCircuit:
        """
        TODO Documentation
        TODO Optimisation de n = 1
        Args:
            n:

        Returns:
        NOT WORKING

        """

        from ..boolean_circuit import BoolCircuit

        def CLA4() -> BoolCircuit:
            def propagate(i): return f"(a{i})^(b{i})"
            def generate(i): return f"(a{i})&(b{i})"

            def carry(
                i): return "c" if i == 0 else f"({generate(i - 1)})^(({propagate(i - 1)})&({carry(i - 1)}))"

            bc1: BoolCircuit = BoolCircuit.parse(f"({propagate(0)})^({carry(0)})",
                                                 f"({propagate(1)})^({carry(1)})",
                                                 f"({propagate(2)})^({carry(2)})",
                                                 f"({propagate(3)})^({carry(3)})",
                                                 f"({propagate(4)})^({carry(4)})",
                                                 generate(1))[0]
            for out in bc1.get_output_ids():
                # à revoir si le node est passé par ref ou par copy
                out_node: node = bc1.get_node_by_id(out)
                out_node.set_label("c'" if int(out_node.get_label()[
                                   1]) == 5 else "r" + out_node.get_label()[1])
            return bc1

        def CLA4n(n: int) -> BoolCircuit:
            bc_1: BoolCircuit = CLA4()  # à opti
            bc_n_sub_one: BoolCircuit = BoolCircuit.carry_lookahead(n-1)

            for i in bc_n_sub_one.get_input_ids():
                node_i: node = bc_n_sub_one[i]

                if node_i.get_label()[0] == 'a':
                    node_i.set_label("A" + node_i.get_label()[1:])
                elif node_i.get_label()[0] == 'b':
                    node_i.set_label("B" + node_i.get_label()[1:])
                elif node_i.get_label()[0] == 'c':
                    node_i.set_label("C")

            for i in bc_n_sub_one.get_output_ids():
                node_i: node = bc_n_sub_one[i]

                if node_i.get_label()[0] == 'r':
                    node_i.set_label("R" + node_i.get_label()[1:])
                elif node_i.get_label() == "c'":
                    node_i.set_label("C'")

            bc_1.iparallel(bc_n_sub_one)
            bcN: BoolCircuit = bc_1

            node_C_prime: node = bcN.get_node_by_regex(r"C'")[0]
            node_c: node = bcN.get_node_by_regex(r"^c$")[0]

            # On s'interesse à la retenue
            bcN.add_edge(list(node_C_prime.get_parents().keys())[
                         0], list(node_c.get_children().keys())[0])
            bcN.remove_node_by_id(node_C_prime.get_id())
            bcN.remove_node_by_id(node_c.get_id())

            # CLA4n
            for node_i in bcN.get_node_by_regex(r"[abr]+"):
                node_i.set_label(node_i.get_label()[
                                 0] + str(int(node_i.get_label()[1:])+(4*n)))
            # CLA4
            for node_i in bcN.get_node_by_regex(r"[ABR]+"):
                node_i.set_label(node_i.get_label().lower())

            bcN.get_node_by_regex(r"C")[0].set_label("c")

            return bcN

        res = CLA4() if n == 1 else CLA4n(n)

        return res

    @classmethod
    def encoder(cls) -> BoolCircuit:
        """
        Creates a Hamming encoder for 2^n-n-1 bits message using 2^n-1 bits (n=3 : 7->4)
        """
        res, _ = cls.parse(
            "((x0)^(x1))^(x3)",
            "((x0)^(x2))^(x3)",
            "(x0)",
            "((x1)^(x2))^(x3)",
            "(x1)",
            "(x2)",
            "(x3)"
        )
        res.evaluate()  # simplify the circuit
        return res

    @classmethod
    def decoder(cls) -> BoolCircuit:
        """
        Creates a Hamming decoder for 2^n-n-1 bits message using 2^n-1 bits (n=3 : 4->7)
        """
        from ..node_class import node
        from ..boolean_circuit import BoolCircuit
        from ..open_digraph import open_digraph
        bc = BoolCircuit(open_digraph.empty())
        inputs = [0]*7
        for i in range(7):
            inputs[i] = bc.add_node(f"x{i}")
            bc.add_input_id(inputs[i])
            if i in [2, 4, 5, 6]:
                newcop = bc.add_node(node.COPY)
                bc.add_edge(inputs[i], newcop)
                inputs[i] = newcop
        xors = [0]*3
        for i in range(3):
            xors[i] = bc.add_node(node.XOR)

        bc.add_edges([(inputs[0], xors[0]),
                      (inputs[1], xors[1]),
                      (inputs[2], xors[0]), (inputs[2], xors[1]),
                     (inputs[3], xors[2]),
                     (inputs[4], xors[0]), (inputs[4],
                      xors[2]), (inputs[5], xors[1]),
                     (inputs[5], xors[2]),
                     (inputs[6], xors[0]), (inputs[6], xors[1]), (inputs[6], xors[2])])
        for i in range(3):
            newcop = bc.add_node(node.COPY)
            bc.add_edge(xors[i], newcop)
            xors[i] = newcop

        outs = [0]*4
        assoc = {0: 2, 1: 4, 2: 5, 3: 6}
        for i in range(4):
            outs[i] = bc.add_node(f"o{i}")
            bc.add_output_id(outs[i])
            newxor = bc.add_node(node.XOR)
            bc.add_edge(newxor, outs[i])
            bc.add_edge(inputs[assoc[i]], newxor)
            outs[i] = newxor
            newand = bc.add_node(node.AND)
            bc.add_edge(newand, outs[i])
            outs[i] = newand

        nots = [0]*3
        for i in range(3):
            newno = bc.add_node(node.NOT)
            bc.add_edge(newno, outs[i])
            nots[i] = newno

        bc.add_edges([
            (xors[0], outs[0]),
            (xors[0], outs[1]),
            (xors[0], nots[2]),
            (xors[0], outs[3]),
            (xors[1], outs[0]),
            (xors[1], nots[1]),
            (xors[1], outs[2]),
            (xors[1], outs[3]),
            (xors[2], nots[0]),
            (xors[2], outs[1]),
            (xors[2], outs[2]),
            (xors[2], outs[3]),
        ])

        # bc.display(url=False)

        x0: str = "((x0)^(x2))^((x4)^(x6))"
        x1: str = "((x1)^(x2))^((x5)^(x6))"
        x3: str = "((x3)^(x4))^((x5)^(x6))"
        res, _ = cls.parse(
            f"((({x0})&({x1}))&(~({x3})))^(x2)",
            f"((({x0})&(~({x1})))&({x3}))^(x4)",
            f"(((~({x0}))&({x1}))&({x3}))^(x5)",
            f"((({x0})&({x1}))&({x3}))^(x6)"
        )
        res.evaluate()  # simplify the circuit
        return bc

    @classmethod
    def CLA_rec(cls, n: int):
        from ..boolean_circuit import BoolCircuit
        from ..node_class import node
        if n == 0:
            g = BoolCircuit.empty()
            for _ in range(79):
                g.add_node(node.COPY)

            edges = [(0, 1),
                     (1, 2), (1, 11),
                     (2, 78),
                     (3, 59), (59, 10),
                     (4, 3), (4, 8),
                     (5, 3), (5, 8),
                     (6, 4),
                     (7, 5),
                     (8, 9),
                     (9, 13), (9, 23),
                     (10, 12), (10, 25),
                     (11, 12), (11, 26),
                     (12, 13),
                     (13, 14),
                     (14, 77),
                     (15, 16),
                     (16, 14), (16, 21),
                     (17, 60),
                     (18, 58), (58, 15), (58, 17),
                     (19, 57), (57, 15), (57, 17),
                     (20, 29),
                     (21, 27), (21, 24),
                     # skip (22,)
                     (23, 27), (23, 40),
                     (24, 28), (24, 39),
                     (25, 28), (25, 43),
                     (26, 28), (26, 44),
                     (27, 20),
                     (28, 20),
                     (29, 76),
                     (30, 29), (30, 36),
                     (31, 30),
                     (32, 35),
                     (61, 31), (61, 32),
                     (62, 31), (62, 32),
                     (33, 61),
                     (34, 62),
                     (35, 48), (35, 63),
                     (36, 45), (36, 38),
                     (37, 45), (37, 64),
                     (38, 46), (38, 41),
                     (39, 46), (39, 42),
                     (40, 46), (40, 65),
                     (41, 47),  (41, 70),
                     (42, 47), (42, 73),
                     (43, 47), (43, 66),
                     (44, 47), (44, 66),
                     (45, 48),
                     (46, 48),
                     (47, 48),
                     (48, 49),
                     (49, 75),
                     (50, 49), (50, 68),
                     (51, 50),
                     (52, 67),
                     (53, 52), (53, 51),
                     (54, 51), (54, 52),
                     (55, 53),
                     (56, 54),
                     (60, 20), (60, 37),
                     (63, 67),
                     (64, 67),
                     (65, 67),
                     (66, 67),
                     (67, 74),
                     (68, 63), (68, 69),
                     (69, 64), (69, 71),
                     (70, 64), (70, 72),
                     (71, 65), (71, 66),
                     (72, 65), (72, 66),
                     (73, 65), (73, 66),

                     ]

            g.add_edges(edges)
            g.set_inputs([0, 6, 7, 19, 18, 33, 34, 55, 56])
            g.set_outputs([74, 75, 76, 77, 78])
            g[0].set_label("c")
            g[6].set_label("a_1")
            g[7].set_label("b_1")
            g[19].set_label("a_2")
            g[18].set_label("b_2")
            g[33].set_label("a_3")
            g[34].set_label("b_3")
            g[55].set_label("a_4")
            g[56].set_label("b_4")
            g[74].set_label("c'")
            g[75].set_label("r_4")
            g[76].set_label("r_3")
            g[77].set_label("r_2")
            g[78].set_label("r_1")

            for idx in [8, 12, 17, 27, 28, 32, 45, 46, 47, 52, 63, 64, 65, 66]:
                g[idx].set_label(node.AND)

            for idx in [13, 20, 48, 67]:
                g[idx].set_label(node.OR)

            for idx in [2, 3, 14, 15, 29, 31, 49, 51]:
                g[idx].set_label(node.XOR)
            g.remove_node_by_id(22)  # forgot
            g.evaluate()  # simplify
            return g

        else:
            gn: BoolCircuit = BoolCircuit.CLA_rec(n - 1)  # left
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
            off = 4*n
            for inp in gn.get_input_ids():
                lab = gn[inp].get_label()
                if 'c' not in lab:
                    r = int(lab[2:])
                    gn[inp].set_label(lab[:2] + str(r+off))
                    refs[gn[inp].get_label()] = gn[inp]

            for out in gn.get_output_ids():
                lab = gn[out].get_label()
                if 'c' not in lab:
                    r = int(lab[2:])
                    gn[out].set_label(lab[:2] + str(r+off))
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
            gn.evaluate()  # simplify
            return gn
