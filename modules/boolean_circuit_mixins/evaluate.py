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
        C = [k  for k, v in n.get_children().items() for _ in range(v)]
        # print("copy founded {}".format(self[P].get_label()))
        # print(self)
        # print("pere : ", P)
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
        return False



    def transform(self: bool_circ):
        """apply only one transformation"""
        import subprocess
        from ..node_class import node
        trans = True
        i = 0
        while trans :
            trans = False
            # self.display(url=False)
            # input("wait for input : ")
            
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
                
                    
        
        
