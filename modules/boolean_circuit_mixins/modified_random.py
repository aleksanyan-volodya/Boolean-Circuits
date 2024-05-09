from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ..boolean_circuit import BoolCircuit
    from ..open_digraph import open_digraph
    from ..node_class import node


class CustomRandom():
    @classmethod
    def customrandom(cls: BoolCircuit, MIN_PER_RANK = 3, MAX_PER_RANK = 5, MIN_RANKS = 8, MAX_RANKS = 8)-> BoolCircuit:
        """
        TODO Docu + Tests

        Custom boolean circuit random generation

        Args:
            n (int): Number of nodes in the circuit


        Returns:
            bool_circ: Boolean circuit object representing the generated random circuit
        """

        from ..boolean_circuit import BoolCircuit
        from ..node_class import node
        import random
        # Creating a DAG with no inputs/outputs
        nodes, adjacency = cls.genDAGinfo()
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
    def genDAGinfo(cls, MIN_PER_RANK = 3, MAX_PER_RANK = 5, MIN_RANKS = 8, MAX_RANKS = 8):
        import random, math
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
        while i<ranks or len(prioritaire)>2:
            # New nodes of 'higher' rank than all nodes generated till now
            if i < ranks :
                new_nodes = random.randint(MIN_PER_RANK, MAX_PER_RANK)  
            else :
                new_nodes = max(math.ceil(len(rank_list[-1])*0.5), 1 )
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
                    for s in sub :
                        res = False
                        for c in adjacency:
                            res |= c[0]==s
                        if not res:
                            prioritaire.append(s)
                for f in rank_list[i]:
                    if random.random() < 0.4: # not
                        s = random.choice(prc)
                        adjacency.append((s, f))
                    else :
                        s = random.choice(list(rank_list[i-1]))
                        adjacency.append((s, f))
                        s = random.choice(prc if prioritaire == [] else prioritaire)
                        adjacency.append((s, f))
                        if len(prioritaire) > (2 if i < ranks else 1):
                            s = random.choice(prioritaire)
                            adjacency.append((s, f))
            # print(adjacency)
                

            nodes += new_nodes
            i+=1
                    
        return nodes, list(set(adjacency))
    
    
    @classmethod
    def genDAGinfo2(cls):
        import random
        MIN_PER_RANK = 3    # Nodes/Rank: How 'fat' the DAG should be
        MAX_PER_RANK = 5
        MIN_RANKS = 8   # Ranks: How 'tall' the DAG should be
        MAX_RANKS = 8
        PERCENT = 0.8  # Chance of having an Edge
        PERCENT2 = 0.3
        nodes = 0
        node_counter = 0

        ranks = random.randint(MIN_RANKS, MAX_RANKS)

        adjacency = []
        rank_list = []
        for i in range(ranks):
            # New nodes of 'higher' rank than all nodes generated till now
            new_nodes = random.randint(MIN_PER_RANK, MAX_PER_RANK)

            liste = []
            for j in range(new_nodes):
                liste.append(node_counter)
                node_counter += 1
            rank_list.append(liste)

            print(rank_list)

            # Edges from old nodes ('nodes') to new ones ('new_nodes')
            if i > 0:
                og_nm1 = set(rank_list[i - 1])
                og_cur = set(rank_list[i])
                nm1, cur = list(og_nm1.copy()), list(og_cur.copy())
                off = len(og_cur)*random.random()
                while len(nm1) < off+max(len(og_nm1), len(og_cur)):
                    nm1.append(random.choice(list(og_nm1)))
                while len(cur) < off+max(len(og_nm1), len(og_cur)):
                    cur.append(random.choice(list(og_cur)))

                random.shuffle(nm1)
                random.shuffle(cur)

                while nm1 and cur:
                    s, f = nm1.pop(), cur.pop()
                    adjacency.append((s, f))


            if i > 1 :
                og_nm1 = set(rank_list[i - 2])
                og_cur = set(rank_list[i])
                nm1, cur = list(og_nm1.copy()), list(og_cur.copy())
                while len(nm1) < max(len(og_nm1), len(og_cur)):
                    nm1.append(random.choice(list(og_nm1)))
                while len(cur) < max(len(og_nm1), len(og_cur)):
                    cur.append(random.choice(list(og_cur)))

                random.shuffle(nm1)
                random.shuffle(cur)

                while nm1 and cur and random.random() < 0.4:
                    s, f = nm1.pop(), cur.pop()
                    adjacency.append((s, f))
                    
            if i > 2 and False:
                og_nm1 = set(rank_list[i - 3])
                og_cur = set(rank_list[i])
                nm1, cur = list(og_nm1.copy()), list(og_cur.copy())
                while len(nm1) < 1+max(len(og_nm1), len(og_cur)):
                    nm1.append(random.choice(list(og_nm1)))
                while len(cur) < 1+max(len(og_nm1), len(og_cur)):
                    cur.append(random.choice(list(og_cur)))

                random.shuffle(nm1)
                random.shuffle(cur)

                while nm1 and cur and random.random() < 0.02:
                    s, f = nm1.pop(), cur.pop()
                    adjacency.append((s, f))


            nodes += new_nodes
        return nodes, adjacency 
        
        
