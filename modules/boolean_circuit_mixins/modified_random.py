from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ..boolean_circuit import BoolCircuit
    from ..open_digraph import open_digraph
    from ..node_class import node


class CustomRandom():
    @classmethod
    def customrandom(cls: BoolCircuit, MIN_PER_RANK=3, MAX_PER_RANK=5, MIN_RANKS=8, MAX_RANKS=8) -> BoolCircuit:
        """
        Génère un circuit booléen aléatoire avec une distribution contrôlée de noeuds et de rangs.

        Parameters:
            MIN_PER_RANK (int): Le nombre minimum de noeuds par rang. Par défaut, 3.
            MAX_PER_RANK (int): Le nombre maximum de noeuds par rang. Par défaut, 5.
            MIN_RANKS (int): Le nombre minimum de rangs. Par défaut, 8.
            MAX_RANKS (int): Le nombre maximum de rangs. Par défaut, 8.

        Returns:
            BoolCircuit: Un circuit booléen généré aléatoirement.
        """

        from ..boolean_circuit import BoolCircuit
        from ..node_class import node
        import random
        # Creating a DAG with no inputs/outputs
        nodes, adjacency = cls.__genDAGinfo()
        bCircuit = BoolCircuit.empty()
        for o in range(nodes):
            bCircuit.add_node()
        for coup in adjacency:
            bCircuit.add_edge(coup[0], coup[1])

        countinput = 0
        countoutput = 0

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
    def __genDAGinfo(cls, MIN_PER_RANK=3, MAX_PER_RANK=5, MIN_RANKS=8, MAX_RANKS=8):
        """
        Génère les informations d'un Directed Acyclic Graph (DAG) aléatoire avec une distribution contrôlée de noeuds et de rangs.

        Parameters:
            MIN_PER_RANK (int): Le nombre minimum de noeuds par rang. Par défaut, 3.
            MAX_PER_RANK (int): Le nombre maximum de noeuds par rang. Par défaut, 5.
            MIN_RANKS (int): Le nombre minimum de rangs. Par défaut, 8.
            MAX_RANKS (int): Le nombre maximum de rangs. Par défaut, 8.

        Returns:
            Tuple[int, List[Tuple[int, int]]]: Un tuple contenant le nombre total de noeuds et la liste des liaisons entre les noeuds.
        """
        import random
        import math
        # MIN_PER_RANK = 3    # Nodes/Rank: How 'fat' the DAG should be
        # MAX_PER_RANK = 5
        # MIN_RANKS = 8   # Ranks: How 'tall' the DAG should be
        # MAX_RANKS = 8
        nodes = 0
        node_counter = 0

        ranks = random.randint(MIN_RANKS, MAX_RANKS)

        adjacency = []
        rank_list = []
        i = 0
        prioritaire = []
        while i < ranks or len(prioritaire) > 2:
            # New nodes of 'higher' rank than all nodes generated till now
            if i < ranks:
                new_nodes = random.randint(MIN_PER_RANK, MAX_PER_RANK)
            else:
                new_nodes = max(math.ceil(len(rank_list[-1])*0.5), 1)
            liste = []
            for j in range(new_nodes):
                liste.append(node_counter)
                node_counter += 1
            rank_list.append(liste)

            # Edges from old nodes ('nodes') to new ones ('new_nodes')
            if i > 0:
                prc = []
                for sub in list(rank_list[:-1]):
                    prc.extend(sub.copy())
                prioritaire = []
                for sub in rank_list[:-(2 if i < ranks else 1)]:
                    for s in sub:
                        res = False
                        for c in adjacency:
                            res |= c[0] == s
                        if not res:
                            prioritaire.append(s)
                for f in rank_list[i]:
                    if random.random() < 0.4:  # not
                        s = random.choice(prc)
                        adjacency.append((s, f))
                    else:
                        s = random.choice(list(rank_list[i-1]))
                        adjacency.append((s, f))
                        s = random.choice(
                            prc if prioritaire == [] else prioritaire)
                        adjacency.append((s, f))
                        if len(prioritaire) > (2 if i < ranks else 1):
                            s = random.choice(prioritaire)
                            adjacency.append((s, f))
            # print(adjacency)

            nodes += new_nodes
            i += 1

        return nodes, list(set(adjacency))
