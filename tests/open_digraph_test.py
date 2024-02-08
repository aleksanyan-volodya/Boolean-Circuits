# from modules import *
import unittest
import sys
import os
root = os.path.normpath(os.path.join("__file__", ".."))
sys.path.append(root)  # allows us to fetch files from the project root

from modules import open_digraph as od

class InitTest(unittest.TestCase):
    def test_init_node(self):
        n0 = od.node(0, 'i', {}, {1: 1})
        #n0_attrs = vars(n0)
        #print(n0_attrs)
        self.assertEqual(n0._node__id, 0)
        self.assertEqual(n0._node__label, 'i')
        self.assertEqual(n0._node__parents, {})
        self.assertEqual(n0._node__children, {1: 1})
        self.assertIsInstance(n0, od.node)

    # def test_open_digraph(self):
    #     n1 = od.node(1, 'a', {5:1}, {3: 1, 2:1})
    #     n2 = od.node(2, 'b', {1:1, 2:2}, {3:2, 4:1})
    #     n3 = od.node(3, 'c', {1:1, 2:2, 5:1}, {2:2})
    #     Out1 = od.node(4, 'Out', {2:1}, {})
    #     In1 = od.node(5, 'Input', {}, {1: 1, 3:1})
        

    #     graph = od.open_digraph([In1.id], [Out1.id], [n1, n2, n3, Out1, In1])
    #     print("graph: \n", graph)
    #     # tests
    #     #for noeud in graph:
    #     #    pass
        
    #     empty = od.open_digraph.empty()

    #     print("empty: \n", empty)
    #     self.assertIsNot(graph.copy(),graph)
        
        
    def test_noder(self):
        identity = 1
        label = "Node 1"
        parents = {2: 1, 3: 2}
        children = {4: 1, 5: 1}
        node1 = od.node(identity, label, parents, children)
        
        node2 = (
            od.node._default()
            .set_id(identity)
            .set_label(label)
            .set_parents(parents)
            .set_children(children)
            )
        
        self.assertEqual(node1,node2)



if __name__ == '__main__':  # the following code is called only when
    unittest.main()  # precisely this file is run
