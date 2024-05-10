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
        
        # TODO fusioner avec la methode de base

        from ..boolean_circuit import BoolCircuit
        from ..node_class import node
        import random

        # creer le graphe acyclique
        nodes, adjacency = cls.__genDAGinfo(MIN_PER_RANK, MAX_PER_RANK, MIN_RANKS, MAX_RANKS)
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
        compteur_node = 0

        ranks = random.randint(MIN_RANKS, MAX_RANKS) # le rang du circuit
        pas_prioritaire = set()
        liaisons = []
        node_goupby_rank = []
        i = 0
        prioritaire = [] # ceux qui n'ont pas de fils on veut limiter le nombre d'output 
        while i < ranks or len(prioritaire) > 2:
            if i < ranks:
                new_nodes = random.randint(MIN_PER_RANK, MAX_PER_RANK)
            else:
                new_nodes = max(math.ceil(len(node_goupby_rank[-1])*0.5), 1)
            liste = []
            for j in range(new_nodes):
                liste.append(compteur_node)
                compteur_node += 1
            node_goupby_rank.append(liste)
            
            if i > 0:
                noeud_precedent = []
                for sub in list(node_goupby_rank[:-1]):
                    noeud_precedent.extend(sub.copy())
                prioritaire = []
                for sub in node_goupby_rank[:-(2 if i < ranks else 1)]:
                    for s in sub:
                        if s not in pas_prioritaire:
                            prioritaire.append(s)
                for f in node_goupby_rank[i]:
                    if random.random() < 0.4:  # not
                        s = random.choice(noeud_precedent)
                        liaisons.append((s, f))
                        pas_prioritaire.add(s)
                    else:
                        s = random.choice(list(node_goupby_rank[i-1]))
                        liaisons.append((s, f))
                        pas_prioritaire.add(s)
                        s = random.choice(
                            noeud_precedent if prioritaire == [] else prioritaire)
                        liaisons.append((s, f))
                        pas_prioritaire.add(s)
                        if len(prioritaire) > (2 if i < ranks else 1):
                            s = random.choice(prioritaire)
                            liaisons.append((s, f))
                            pas_prioritaire.add(s)

            nodes += new_nodes
            i += 1

        return nodes, list(set(liaisons))
