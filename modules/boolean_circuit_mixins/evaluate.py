from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ..boolean_circuit import BoolCircuit
    from ..node_class import node

# TODO + de modularité

import inspect 

class Evaluation():
    i: int
    __log: bool
    __maxH: int
    __maxW: int
    # __tempfolder
    # __gitoutput
    __evaluation_data : dict # data about last evaluation

    def evaluate(self: BoolCircuit, gifoutput=None, debug=False):
        """
        Permet de reduire et evaluer un circuit

        Paramètres :
            gifoutput : str, optionnel
                Chemin de sortie pour le fichier GIF généré. Par défaut, None.
            debug : bool, optionnel
                Si True, active le mode debug pour l'évaluation. Par défaut, False.
        """
        import tempfile

        transformable = True
        Evaluation.__log = bool(gifoutput)
        Evaluation.i = 0
        Evaluation.resetData()

        if Evaluation.__log:
            Evaluation.__tempfolder = tempfile.mkdtemp()
            Evaluation.__gitoutput = gifoutput
            Evaluation.__maxW = 0
            Evaluation.__maxH = 0

        while transformable:
            if Evaluation.__log:
                Evaluation.__log_highligth(self)
            transformable = False
            Evaluation.i += 1
            # print(Evaluation.i)
            if debug:
                self.display(url=False)
                input('i wait : ..')
            from itertools import chain
            for n in chain(map(self.get_node_by_id, self.get_input_ids()), self.get_nodes()):
                # could use a match case
                if n.is_alone():
                    del self[n]
                    transformable = True
                elif n.is_bit():
                    transformable |= self.bit_pattern_matcher(n)
                elif n.is_neutral():
                    transformable |= self.neutral_eval(n)
                elif n.is_copy_delete():
                    self.deletation(self[n.get_unique_parents()], n)
                    transformable = True
                elif n.is_copy():
                    transformable |= self.copynode_pattern_matcher(n)
                elif n.is_not():
                    transformable |= self.notnode_pattern_matcher(n)
                elif n.is_and():
                    transformable |= self.andnode_pattern_matcher(n)
                elif n.is_or():
                    transformable |= self.ornode_pattern_matcher(n)
                elif n.is_xor():
                    transformable |= self.xornode_pattern_matcher(n)

                if transformable:
                    Evaluation.i += 1
                    break

        if Evaluation.__log:
            self.gifity()

    def resetData():
        Evaluation.__evaluation_data = {}
    
    def addData(name):
        if name not in Evaluation.__evaluation_data :
            Evaluation.__evaluation_data[name] = 1
        else :
            Evaluation.__evaluation_data[name] += 1
        
    def get_data(self):
        return Evaluation.__evaluation_data

    def copy_eval(self: BoolCircuit, bit: node, copynode: node):
        """
        Evaluation d'un copy
        """
        Evaluation.__log_highligth(self, bit, copynode)
        # todo add new bits to next to eval
        for c in copynode.bget_children():
            newbit = self.add_node(bit.get_label())
            self.add_edge(newbit, c)
        # del self[bit]
        del self[copynode]
        del self[bit]

    def not_eval(self: BoolCircuit, bit: node, notnode: node):
        """Evaluation d'un not"""
        Evaluation.__log_highligth(self,  bit, notnode)

        # todo add bit ton next eval
        from ..node_class import node
        if bit.is_one():
            bit.set_label(node.ZERO)
        elif bit.is_zero():
            bit.set_label(node.ONE)
        else:
            raise "no but damm where is type safety ?"
        self.add_edge(bit.get_id(), notnode.bget_children())
        del self[notnode]

    def bad_cdition(self: BoolCircuit, bit: node, cnode: node, cdt):
        """
        Block the rest if bad condition
        for rules AND and OR from TP11
        """
        Evaluation.__log_highligth(self, bit, cnode)

        from ..node_class import node
        if not cdt(bit):
            del self[bit]
            return
        # else
        self.add_edge(bit.get_id(), cnode.bget_children())
        for p in cnode.getlistparentmul():
            if p == bit.get_id():
                continue
            newcpoy = self.add_node(node.COPY)
            self.add_edge(p, newcpoy)
        del self[cnode]

    def and_eval(self: BoolCircuit, bit: node, andnode: node):
        """evaluate an and"""
        from ..node_class import node
        self.bad_cdition(bit, andnode, node.is_zero)

    def or_eval(self: BoolCircuit, bit: node, ornode: node):
        """evaluate an OR"""
        from ..node_class import node
        self.bad_cdition(bit, ornode, node.is_one)

    def xor_eval(self: BoolCircuit, bit: node, xornode: node):
        """Evaluate a XOR"""
        # todo add the not to next eval
        Evaluation.__log_highligth(self, bit, xornode)

        from ..node_class import node
        if bit.is_zero():
            del self[bit]
        elif bit.is_one():
            del self[bit]
            newnot = self.add_node(node.NOT)
            nexte = xornode.bget_children()
            self.remove_edge(xornode.get_id(), nexte)
            self.add_edge(xornode.get_id(), newnot)
            self.add_edge(newnot, nexte)

    def neutral_eval(self: BoolCircuit, netral: node) -> bool:
        """Evaluate a neutral element"""
        from ..node_class import node
        Evaluation.__log_highligth(self, netral)

        # todo add the bit to next eval
        if netral.is_or() or netral.is_xor():
            netral.set_label(node.ZERO)
            return True
        elif netral.is_and():
            netral.set_label(node.ONE)
            return True
        else:
            print(netral)
            raise Exception("idk what is the neutral of this node")

    def bit_pattern_matcher(self: BoolCircuit, bitnode: node):
        """
        reconize a pattern and apply transform
        return true if a pattern have been reconized and performed
        """
        # if noden is a bit
        from ..node_class import node
        if bitnode.bget_children() == []:
            self.remove_node_by_id(bitnode.get_id())
            return True
        # else
        c = bitnode.bget_children()
        c = self[c]

        if c.is_copy_delete():
            self.deletation(bitnode, c)
            return True
        elif c.is_copy():
            self.copy_eval(bitnode, c)
            return True
        elif c.is_not():
            self.not_eval(bitnode, c)
            return True
        elif c.is_and():
            self.and_eval(bitnode, c)
            return True
        elif c.is_or():
            self.or_eval(bitnode, c)
            return True
        elif c.is_xor():
            self.xor_eval(bitnode, c)
            return True
        # else :
        return False

    def copynode_pattern_matcher(self: BoolCircuit, copynode: node):
        """
        reconize the pattern and apply transform
        return true if a pattern have been reconized and performed
        """
        if len(copynode.getlistchildmul()) == 1:
            self.as_identity(copynode)
            return True
        for c in copynode.get_children():
            if self[c].is_copy():
                self.copy_associativity(copynode, self[c])
                return True
            elif self[c].is_xor() and copynode.get_children()[c] >= 2:
                self.xor_involution(copynode, self[c])
                return True
            elif copynode.get_children()[c] >= 2:
                self.remove_parallel_edges(copynode.get_id(), c)
                self.add_edge(copynode.get_id(), c)
                return True

        P = copynode.get_unique_parents()
        Pn = self[P]
        if Pn.is_bit():
            self.copy_eval(Pn, copynode)
            return True
        elif Pn.is_copy():
            self.copy_associativity(Pn, copynode)
            return True
        elif Pn.is_not():
            self.not_trough_copy(Pn, copynode)
            return True
        else:
            return False

    def notnode_pattern_matcher(self: BoolCircuit, notnode: node):
        """
        reconize the pattern and apply transform
        return true if a pattern have been reconized and performed
        """
        C = self[notnode.bget_children()]
        if C.is_copy_delete():
            self.deletation(notnode, C)
            return True
        elif C.is_xor():
            self.not_trough_xor(notnode, C)
            return True
        elif C.is_copy():
            self.not_trough_copy(notnode, C)
            return True
        elif C.is_not():
            self.not_involution(notnode, C)
            return True

        P = notnode.get_unique_parents()
        Pn = self[P]
        if Pn.is_bit():
            self.not_eval(Pn, notnode)
            return True
        elif Pn.is_not():
            self.not_involution(Pn, notnode)
            return True
        return False

    def andnode_pattern_matcher(self: BoolCircuit, andnode: node):
        """
        reconize the pattern and apply transform
        return true if a pattern have been reconized and performed
        """
        if len(andnode.get_parents().keys()) == 1:
            self.as_identity(andnode)
            return True

        C = self[andnode.bget_children()]
        if C.is_copy_delete():
            self.deletation(andnode, C)
            return True
        if C.is_and():
            self.simple_association(andnode, C)
            return True

        if all(map(lambda x: self[x].is_not(), andnode.get_parents())):
            self.deMorgan(andnode)
            return True

        parents = andnode.get_parents()
        for p in parents:
            pn = self[p]
            if pn.is_bit():
                self.and_eval(pn, andnode)
                return True
            elif pn.is_and():
                self.simple_association(pn, andnode)
                return True
            elif pn.is_or():
                inter = set(pn.get_parents()) & set(parents)
                if len(inter) == 1:
                    nodeA = self[inter.pop()]
                    self.absorbtion(nodeA, pn, andnode)
                    return True
            elif pn.is_copy():
                if C.is_or() and C in pn.getlistchildmul():
                    self.absorbtion(pn, andnode, C)
                    return True
            elif pn.is_not() and C.is_and() and self[pn.get_unique_parents()].is_copy():
                inter = set(C.getlistparentmul()) & set(
                    [pn.get_unique_parents()])
                if len(inter) == 1:
                    copynode = self[inter.pop()]
                    self.allegement(copynode, pn)
                    return True

        return False

    def ornode_pattern_matcher(self: BoolCircuit, ornode: node):
        """
        reconize the pattern and apply transform
        return true if a pattern have been reconized and performed
        """
        if len(ornode.get_parents().keys()) == 1:
            self.as_identity(ornode)
            return True
        C = self[ornode.bget_children()]
        if C.is_copy_delete():
            self.deletation(ornode, C)
            return True
        if C.is_or():
            self.simple_association(ornode, C)
            return True

        if all(map(lambda x: self[x].is_not(), ornode.get_parents())):
            self.deMorgan(ornode)
            return True

        parents = ornode.get_parents()
        for p in parents:
            pn = self[p]
            if pn.is_bit():
                self.or_eval(pn, ornode)
                return True
            if pn.is_or():
                self.simple_association(pn, ornode)
                return True
            elif pn.is_and():
                inter = set(pn.getlistparentmul()) & set(parents)
                if len(inter) == 1:
                    nodeA = self[inter.pop()]
                    self.absorbtion(nodeA, pn, ornode)
                    return True
            elif pn.is_copy():
                if C.is_and() and C in pn.getlistchildmul():
                    self.absorbtion(pn, ornode, C)
                    return True
            elif pn.is_not() and C.is_and() and self[pn.get_unique_parents()].is_copy():
                inter = set(C.getlistparentmul()) & set(
                    [pn.get_unique_parents()])
                if len(inter) == 1:
                    copynode = self[inter.pop()]
                    self.allegement(copynode, pn)
                    return True
        return False

    def xornode_pattern_matcher(self: BoolCircuit, xornode: node):
        """
        reconize the pattern and apply transform
        return true if a pattern have been reconized and performed
        """
        # if len(xornode.getlistparentmul())==1:
        # self.as_not(xornode)
        # return True
        C = self[xornode.bget_children()]
        if C.is_xor():
            self.xor_associativity(xornode, C)
            return True
        elif C.is_copy_delete():
            self.deletation(xornode, C)
            return True
        # todo set child as next to eval

        parents = xornode.get_parents()
        for p in parents:
            pn = self[p]
            if pn.is_bit():
                self.xor_eval(pn, xornode)
                return True
            if pn.is_xor():
                self.xor_associativity(pn, xornode)
                return True
                # todo reset current as next to eval
            if pn.is_copy() and xornode.get_parents()[p] >= 2:
                self.xor_involution(pn, xornode)
                return True
            if pn.is_not():
                self.not_trough_xor(pn, xornode)
                return True

        return False

    def xor_associativity(self: BoolCircuit, parentXor: node, childXor: node):
        """
        perform xor association
        """
        Evaluation.addData("xor_associativity")
        Evaluation.__log_highligth(self, parentXor, childXor)
        for p in parentXor.getlistparentmul():
            self.add_edge(p, childXor.get_id())
        del self[parentXor]

    def copy_associativity(self: BoolCircuit, parentCopy: node, childCopy: node):
        """
        perform copy association
        """
        Evaluation.addData("copy_associativity")
        Evaluation.__log_highligth(self, parentCopy, childCopy)
        for c in childCopy.getlistchildmul():
            self.add_edge(parentCopy.get_id(), c)
        del self[childCopy]

    def xor_involution(self: BoolCircuit, copynode: node, xornode: node):
        """
        perform xor involution
        """
        Evaluation.addData("xor_involution")
        Evaluation.__log_highligth(self, copynode, xornode)
        copId = copynode.get_id()
        parents = xornode.get_parents()  # reference
        while copId in parents and parents[copId] >= 2:
            self.remove_edge(copynode.get_id(), xornode.get_id())

    def deletation(self: BoolCircuit, opnode: node, copynode: node):
        """
        perform a delete copy node
        """
        from ..node_class import node
        Evaluation.addData("deletation")
        assert len(opnode.getlistchildmul()) == 1,  "not an operator"
        Evaluation.__log_highligth(self, opnode, copynode)
        for p in opnode.getlistchildmul():
            newcop = self.add_node(node.COPY)
            self.add_edge(p, newcop)
        del self[copynode]
        for p in opnode.get_parents():
            newdeletcop = self.add_node(node.COPY)
            self.add_edge(p, newdeletcop)
        del self[opnode]
        # self[opnode].set_label(node.COPY)

    def not_trough_xor(self: BoolCircuit, notnode: node, xornode: node):
        """
        pass a not trough a xor
        """
        Evaluation.addData("not_trough_xor")
        Evaluation.__log_highligth(self, notnode, xornode)

        self.add_edge(notnode.get_unique_parents(), notnode.bget_children())
        self.remove_edge(notnode.get_unique_parents(), notnode.get_id())
        self.remove_edge(notnode.get_id(), notnode.bget_children())
        self.add_edge(notnode.get_id(), xornode.bget_children())
        self.remove_edge(xornode.get_id(), xornode.bget_children())
        self.add_edge(xornode.get_id(), notnode.get_id())

    def not_trough_copy(self: BoolCircuit, notnode: node, copynode: node):
        """
        move not throught a copy node
        """
        from ..node_class import node
        Evaluation.addData("not_trough_copy")
        Evaluation.__log_highligth(self, notnode, copynode)

        self.add_edge(notnode.get_unique_parents(), copynode.get_id())
        for c in copynode.getlistchildmul():
            newnot = self.add_node(node.NOT)
            self.add_edge(newnot, c)
            self.remove_edge(copynode.get_id(), c)
            self.add_edge(copynode.get_id(), newnot)
        del self[notnode]

    def not_involution(self: BoolCircuit, topnot: node, bottomnot: node):
        """
        perform a not involution
        """
        Evaluation.addData("not_involution")
        Evaluation.__log_highligth(self, topnot, bottomnot)

        self.add_edge(topnot.get_unique_parents(), bottomnot.bget_children())
        del self[topnot]
        del self[bottomnot]

    def as_identity(self: BoolCircuit, idnode: node):
        """
        transform a node into identity
        """
        Evaluation.addData("as_identity")
        assert len(idnode.getlistchildmul()) == 1, "not a identity node (c)"
        assert len(idnode.get_parents().keys()) == 1, "not a identity node (p)"
        Evaluation.__log_highligth(self, idnode)
        self.add_edge(idnode.getlistparentmul()[
                      0], idnode.getlistchildmul()[0])
        del self[idnode]

    def simple_association(self: BoolCircuit, parent: node, child: node):
        """
        perfom simple associativity of operator
        """
        Evaluation.addData("simple_association")
        for p in parent.getlistparentmul():
            self.add_edge(p, child.get_id())
        del self[parent]

    def absorbtion(self: BoolCircuit, nodeA: node, topoperation: node, bottomoperation: node):
        """
        perform Absorbtion theorem

        A.(A+B) = A
         ^ bottom operation
        A+(A.B) = A
            ^ top operation
        """
        from ..node_class import node
        assert topoperation.bget_children() == bottomoperation.get_id()
        assert nodeA.is_copy()
        Evaluation.addData("absorbtion")
        self.remove_edge(nodeA.get_id(), topoperation.get_id())

        for p in topoperation.getlistparentmul():
            self.remove_edge(p, topoperation.get_id())
            newdeletecopy = self.add_node(node.COPY)
            self.add_edge(p, newdeletecopy)
        del self[topoperation]

        self.add_edge(nodeA.get_id(), bottomoperation.get_id())

    def deMorgan(self: BoolCircuit, midnode: node):
        """
        preform De Morgan Theorems

        !A.!B = !(A+B)
        !A+!B = !(A.B)
        """
        from ..node_class import node
        assert all(map(lambda x: self[x].is_not(), midnode.get_parents()))
        Evaluation.addData("deMorgan")
        newnot = self.add_node(node.NOT)
        if midnode.is_and():
            newop = self.add_node(node.OR)
        elif midnode.is_or():
            newop = self.add_node(node.AND)
        else:
            raise Exception("This node wasnt attended")
        self.add_edge(newop, newnot)
        self.add_edge(newnot, midnode.bget_children())
        for p in midnode.getlistparentmul():
            parent = self[p].get_unique_parents()
            self.add_edge(parent, newop)
            del self[p]
        del self[midnode]

    def allegement(self: BoolCircuit, nodeA: node, notnode: node):
        """
        Perform allegement theorem
        A.(!A+B)=A.B
        A+(!A.B)=A+B
        """
        assert nodeA.is_copy()
        Evaluation.addData("allegement")
        del self[notnode]

    # def inclusion(self: BoolCircuit, copyA:node, copyB:node):
    #     pass
    # # La big flemme, en plus on ne va vrm pas en rencontrer souvent
    
    
    def __log_highligth(g, *nodes):
        """
        Pour faire un aafichage avec les noeuds choisi en vert
        """
        if not Evaluation.__log:
            return
        import os
        import subprocess
        import imageio.v3 as imageio
        fmt = {
            lambda x: any(x.get_id() == n.get_id() for n in nodes):
                {"fillcolor": "\"#33ff3380\"", "style": "filled"}
        } if nodes else {}

        dotfilename = os.path.join(
            Evaluation.__tempfolder, str(1+Evaluation.i)+".dot")
        pngfilename = os.path.join(
            Evaluation.__tempfolder, str(1+Evaluation.i)+".png")
        g.save_as_dot_file(dotfilename, additionnalfmt=fmt)
        commande_base = ['dot', '-Tpng']
        commande = commande_base + [dotfilename, '-o', pngfilename]
        subprocess.run(commande)
        subprocess.run(["rm", dotfilename])
        img_shape = imageio.imread(pngfilename).shape
        h = img_shape[0]
        w = img_shape[1]
        Evaluation.__maxW = max(Evaluation.__maxW, w)
        Evaluation.__maxH = max(Evaluation.__maxH, h)

    def gifity(self):
        """
        generate the gif of the evaluation
        """
        import os
        import imageio.v3 as imageio
        import numpy as np

        print("resizing images")

        def atoi(text):
            return int(text) if text.isdigit() else text
        import re

        def natural_keys(text):
            return [atoi(c) for c in re.split(r'(\d+)', text)]

        pngs = sorted(os.listdir(Evaluation.__tempfolder), key=natural_keys)
        images = []
        for fichier in pngs:
            # print(fichier)
            chemin_image = os.path.join(Evaluation.__tempfolder, fichier)
            img = imageio.imread(chemin_image)

            if img.shape[2] == 4:
                img = img[:, :, :3]

            hauteur, largeur, d = img.shape
            nouvelle_image = np.ones(
                (Evaluation.__maxH, Evaluation.__maxW, d), dtype=np.uint8) * 255
            debut_x = (Evaluation.__maxW - largeur) // 2
            debut_y = (Evaluation.__maxH - hauteur) // 2
            nouvelle_image[debut_y:debut_y+hauteur,
                           debut_x:debut_x+largeur, :] = img

            imageio.imwrite(chemin_image, nouvelle_image)
            images.append(nouvelle_image)

        import imageio.v2 as imageio
        print(f"generating the gif ({Evaluation.__gitoutput})")
        imageio.mimsave(Evaluation.__gitoutput, images, loop=0)
