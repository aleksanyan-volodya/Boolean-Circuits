from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ..boolean_circuit import bool_circ
    from ..node_class import node


class Evaluation():
    def apply_copy_transform(self: bool_circ, n: node):  # the node is COPY
        from ..node_class import node
        # TODO compress
        if list(n.get_parents().keys()) == [] :
            self.remove_node_by_id(n.get_id()) # this
            return True
        P: int = list(n.get_parents().keys())[0]
        C = [k  for k, v in n.get_children().items()]
        # print("copy founded {}".format(self[P].get_label()))
        # print(self)
        # print("pere : ", P)
        for c in C:
            if self[c].is_xor():
                while c in n.get_children() and n.get_children()[c] >= 2: #involution
                    self.remove_edge(n.get_id(), c)
                    self.remove_edge(n.get_id(), c)

        C = [k  for k, v in n.get_children().items() for _ in range(v)]

        if (self[P].is_zero()):
            for c in C:
                inp = self.add_node(node.ZERO)
                # self.add_input_id(inp)
                self.add_edge(inp, c)

            self.remove_node_by_id(P)
            self.remove_node_by_id(n.get_id())
            return True
        if (self[P].is_one()):
            for c in C:
                inp = self.add_node(node.ONE)
                # self.add_input_id(inp)
                self.add_edge(inp, c)

            self.remove_node_by_id(P)
            self.remove_node_by_id(n.get_id())
            return True

        if self[P].is_copy() :
            for c in [k for k,v in n.get_children().items() for _ in range(v)]:
                self.add_edge(P, c)
                self.remove_edge(n.get_id(), c)
            self.remove_node_by_id(n.get_id())
            return True


        return False

    def apply_no_transform(self: bool_circ, n: node):  # the node is NOT
        from ..node_class import node
        # TODO compress
        P: int = list(n.get_parents().keys())[0]
        if (self[P].is_one()):
            n.set_label(node.ZERO)
            # self.add_input_id(n.get_id())
            self.remove_node_by_id(P)
            return True
        if (self[P].is_zero()):
            n.set_label(node.ONE)
            # self.add_input_id(n.get_id())
            self.remove_node_by_id(P)
            return True
        return False

    def apply_and_transform(self: bool_circ, n: node):
        from ..node_class import node
        zerofind = []
        onefind = []
        other = []
        for p in n.get_parents().keys():
            if self[p].is_one():
                onefind.append(p)
            elif self[p].is_zero():
                zerofind.append(p)
            else:
                other.append(p)

        for o in onefind:
            self.remove_node_by_id(o)
            return True

        if zerofind != []:
            for o in other:
                cop = self.add_node(node.COPY)
                self.add_edge(o, cop)
                self.remove_edge(o, n.get_id())
            for z in zerofind:
                self.remove_node_by_id(z)
            n.set_label(node.ZERO)
            # self.add_input_id(n.get_id())
            return True
        elif other == []:
            n.set_label(node.ONE)
            return True
        return False



    def apply_or_transform(self: bool_circ, n: node):
        from ..node_class import node
        zerofind, onefind, other = [], [], []
        for p in n.get_parents().keys():
            if self[p].is_one():
                onefind.append(p)
            elif self[p].is_zero():
                zerofind.append(p)
            else:
                other.append(p)

        # print(zerofind, onefind, other)

        for z in zerofind:
            # print('remove zeros')
            self.remove_node_by_id(z)
            return True
        if onefind != []:
            # print('remove one')
            # print('bcause onefind is {}'.format(onefind))
            for o in other:
                cop = self.add_node(node.COPY)
                self.remove_edge(o, n.get_id())
                self.add_edge(o, cop)
            for o in onefind:
                self.remove_node_by_id(o)
            n.set_label(node.ONE)
            # self.add_input_id(n.get_id())
            return True
        elif other == []:
            # print('other')
            n.set_label(node.ZERO)
            return True
        return False

    def xou(self: bool_circ, n: node):
        from ..node_class import node
        # todo faire involution d'abord

        for c in n.get_children().keys(): # only one anyway
            if self[c].is_xor():
                for p in [k for k,v in n.get_parents().items() for _ in range(v)]:
                    self.add_edge(p, c)

                self.remove_node_by_id(n.get_id())
                return
                # n = self[c] # todo

        zerofind, onefind, other = [], [], []
        for p in n.get_parents().keys():
            if self[p].is_one():
                onefind.append(p)
            elif self[p].is_zero():
                zerofind.append(p)
            else:
                other.append(p)

        for z in zerofind:
            self.remove_node_by_id(z)
            return True
        if onefind != []:
            for o in onefind:
                nect = list(n.get_children().keys())[0]
                self.remove_node_by_id(o)
            # self.remove_edge(n.get_id(), list(n.get_children().keys())[0])
                notnode = self.add_node(node.NOT)
                self.add_edge(n.get_id(), notnode)
                self.remove_edge(n.get_id(), nect)
                self.add_edge(notnode, nect)
            # n.set_label(node.ONE)
            return True
        elif other == []:
            n.set_label(node.ZERO)
            return True
        elif other != []:
            res = False
            for p in other:
                if self[p].is_xor(): # associativié
                    for pp in [k for k,v in self[p].get_parents().items() for _ in range(v)]:
                        self.add_edge(pp, n.get_id())
                    self.remove_node_by_id(p)
                    res = True

                while p in n.get_parents() and n.get_parents()[p] >= 2: #involution
                    self.remove_edge(p, n.get_id())
                    self.remove_edge(p, n.get_id())
            return res
        return False



    def transform(self: bool_circ):
        """apply only one transformation"""
        import subprocess
        from ..node_class import node
        trans = True
        i = 0
        while trans :
            trans = False
            self.display(url=False)
            input("wait for input : ")

            for noden in self.get_nodes():
                # print("try perform : ", noden)
                if noden.is_one():
                    continue
                elif noden.is_zero():
                    continue
                elif noden.is_copy():
                    if not self.apply_copy_transform(noden) : continue
                    trans = True
                    break;
                elif noden.is_not():
                    if not self.apply_no_transform(noden) : continue
                    trans = True
                    break;
                elif noden.is_and():
                    if not self.apply_and_transform(noden) : continue
                    trans = True
                    break;
                elif noden.is_or():
                    if not self.apply_or_transform(noden) : continue
                    trans = True
                    break;
                elif noden.is_xor():
                    if not self.xou(noden) : continue
                    trans = True
                    break;
            # if  (i+2)%5 == 0:
                # self.display(url=False)#, verbose=True)

            # dot_file_path = "./gif/" + str(i) + ".dot"
            # self.save_as_dot_file(dot_file_path)
            # image_file_path = "./gif/" + str(i) + ".jpg"
            # command = ['dot', '-Tjpg', dot_file_path, '-o', image_file_path]
            # subprocess.run(command)
            # command = ["rm", dot_file_path]
            # subprocess.run(command)



            i += 1
            # if i==50:

                # break





    def copy_eval(self: bool_circ, bit:node, copynode:node):
        """table copy"""
        # todo add new bits to next to eval
        for c in copynode.bget_children():
            newbit = self.add_node(bit.get_label())
            self.add_edge(newbit, c)
        # del self[bit.get_id()]
        del self[copynode.get_id()]
        del self[bit.get_id()]

    def not_eval(self: bool_circ, bit:node, notnode:node):
        # todo add bit ton next eval
        from ..node_class import node
        if bit.is_one():
            bit.set_label(node.ZERO)
        elif bit.is_zero():
            bit.set_label(node.ONE)
        else :
            raise "no but damm where is type safety ?"
        self.add_edge(bit.get_id(), notnode.bget_children())
        del self[notnode.get_id()]

    def bad_cdition(self: bool_circ, bit:node, cnode:node, cdt):
        """cnode should not be a copy, but an operator"""
        from ..node_class import node
        if not cdt(bit):
            del self[bit.get_id()]
            return
        # else
        self.add_edge(bit.get_id(), cnode.bget_children())
        for p in cnode.getlistparentmul():
            if p == bit.get_id(): continue
            newcpoy = self.add_node(node.COPY)
            self.add_edge(p, newcpoy)
        del self[cnode.get_id()]

    def and_eval(self: bool_circ, bit:node, andnode:node):
        from ..node_class import node
        self.bad_cdition(bit, andnode, node.is_zero)

    def or_eval(self: bool_circ, bit:node, ornode:node):
        from ..node_class import node
        self.bad_cdition(bit, ornode, node.is_one)

    def xor_eval(self: bool_circ, bit:node, xornode:node):
        # todo add the not to next eval
        from ..node_class import node
        if bit.is_zero():
            del self[bit.get_id()]
        elif bit.is_one():
            del self[bit.get_id()]
            newnot = self.add_node(node.NOT)
            nexte = xornode.bget_children()
            self.remove_edge(xornode.get_id(), nexte)
            self.add_edge(xornode.get_id(), newnot)
            self.add_edge(newnot, nexte)

    def neutral_eval(self:bool_circ, netral:node) -> bool:
        from ..node_class import node
        # todo add the bit to next eval
        if netral.is_or() or netral.is_xor():
            netral.set_label(node.ZERO)
            return True
        elif netral.is_and():
            netral.set_label(node.ONE)
            return True
        else :
            print(netral)
            raise Exception("idk what is the neutral of this node")


    def bit_check(self, bitnode:node, cdt):
        assert bitnode.is_bit(), "this is not a bit"
        return cdt(self[bitnode.bget_children()])

    def bit_cdt_copy_eval(self:bool_circ, bitnode:node):
        from ..node_class import node
        return self.bit_check(bitnode, node.is_copy)

    def bit_cdt_not_eval(self:bool_circ, notnode:node):
        from ..node_class import node
        return self.bit_check(notnode, node.is_not)

    def bit_eval(self:bool_circ, bitnode:node):
        # if noden is a bit
        from ..node_class import node
        if bitnode.bget_children() == []:
            self.remove_node_by_id(bitnode.get_id())
            return True
        # else
        c = bitnode.bget_children()
        c = self[c]

        if self.bit_check(bitnode, node.is_copy):
            self.copy_eval(bitnode, c)
            return True
        elif self.bit_check(bitnode, node.is_not):
            self.not_eval(bitnode, c)
            return True
        elif self.bit_check(bitnode, node.is_and):
            self.and_eval(bitnode, c)
            return True
        elif self.bit_check(bitnode, node.is_or):
            self.or_eval(bitnode, c)
            return True
        elif self.bit_check(bitnode, node.is_xor):
            self.xor_eval(bitnode, c)
            return True
        # else :
        return False

    def copynode_eval(self:bool_circ, copynode:node):
        
        for c in copynode.get_children():
            if self[c].is_copy():
                self.copy_associativity(copynode, self[c])
                return True
            elif self[c].is_xor() and copynode.get_children()[c] >= 2:
                self.xor_involution(copynode, self[c])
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
        else :
            return False

    def notnode_eval(self : bool_circ, notnode: node):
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

    def andnode_eval(self:bool_circ, andnode:node):
        C = self[andnode.bget_children()]
        if C.is_copy_delete():
            self.deletation(andnode, C)
            return True
            
        parents = andnode.get_parents()
        for p in parents:
            pn = self[p]
            if pn.is_bit():
                self.and_eval(pn, andnode)
                return True
        return False

    def ornode_eval(self:bool_circ, ornode:node):
        C = self[ornode.bget_children()]
        if C.is_copy_delete():
            self.deletation(ornode, C)
            return True
            
        parents = ornode.get_parents()
        for p in parents:
            pn = self[p]
            if pn.is_bit():
                self.or_eval(pn, ornode)
                return True
        return False

    def xornode_eval(self:bool_circ, xornode:node):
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
                self.xor_involution(pn,xornode)
                return True
            if pn.is_not():
                self.not_trough_xor(pn, xornode)
                return True

        return False

    def evaluate(self: bool_circ):
        def is_neutral(n:node):
            return (n.is_and() or n.is_or() or n.is_xor()) and len(n.get_parents()) == 0
        def is_alone(n:node):
            return len(n.get_children()) == 0 and len(n.get_parents()) == 0
        transformable = True
        i=0
        while transformable:
            transformable = False
            # print(i, end='\r')
            # i+=1
            # self.display(url=False)
            # input('i wait : ..')
            for n in self.get_nodes():
                print(n)
                if is_alone(n):
                    print("alone")
                    del self[n.get_id()]
                    transformable = True
                elif n.is_bit():
                    print("bit")
                    transformable |=self.bit_eval(n)
                elif is_neutral(n):
                    print("neutral")
                    transformable |= self.neutral_eval(n)
                elif n.is_copy():
                    print("copy")
                    transformable |= self.copynode_eval(n)
                elif n.is_not():
                    print("not")
                    transformable |= self.notnode_eval(n)
                elif n.is_and():
                    print("and")
                    transformable |= self.andnode_eval(n)
                elif n.is_or():
                    print("or")
                    transformable |= self.ornode_eval(n)
                elif n.is_xor():
                    print("xor")
                    transformable |= self.xornode_eval(n)

                if transformable :
                    break

    def xor_associativity(self:bool_circ, parentXor:node, childXor:node):
        for p in parentXor.getlistparentmul():
            self.add_edge(p, childXor.get_id())
        del self[parentXor.get_id()]

    def copy_associativity(self:bool_circ, parentCopy:node, childCopy:node):
        for c in childCopy.getlistchildmul():
            self.add_edge(parentCopy.get_id(), c)
        del self[childCopy.get_id()]

    def xor_involution(self:bool_circ, copynode:node, xornode:node):
        copId = copynode.get_id()
        parents = xornode.get_parents() # reference
        while copId in parents and parents[copId] >= 2:
            self.remove_edge(copynode.get_id(), xornode.get_id())

    def deletation(self:bool_circ, opnode:node, copynode:node):
        from ..node_class import node
        assert len(opnode.getlistchildmul())==1,  "not an operator"
        for p in opnode.getlistchildmul():
            newcop = self.add_node(node.COPY)
            self.add_edge(p,newcop)
        del self[copynode.get_id()]
        del self[opnode.get_id()]

    def not_trough_xor(self:bool_circ, notnode:node, xornode:node):
        self.add_edge(notnode.get_unique_parents(), notnode.bget_children())
        self.remove_edge(notnode.get_unique_parents(), notnode.get_id())
        self.remove_edge(notnode.get_id(), notnode.bget_children())
        self.add_edge(notnode.get_id(), xornode.bget_children())
        self.remove_edge(xornode.get_id(), xornode.bget_children())
        self.add_edge(xornode.get_id(), notnode.get_id())

    def not_trough_copy(self:bool_circ, notnode:node, copynode:node):
        from ..node_class import node
        self.add_edge(notnode.get_unique_parents(), copynode.get_id())
        for c in copynode.getlistchildmul():
            newnot = self.add_node(node.NOT)
            self.add_edge(newnot, c)
            self.add_edge(copynode.get_id(), c)
            self.add_edge(copynode.get_id(), newnot)
        del self[notnode.get_id()]

    def not_involution(self:bool_circ, topnot:node, bottomnot:node):
        self.add_edge(topnot.get_id(), bottomnot.get_id())
        del self[topnot]
        del self[bottomnot]



