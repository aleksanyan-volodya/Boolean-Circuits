# from modules import *

import unittest
import os
import sys

if True: # for not moving during formatting
    root = os.path.normpath(os.path.join("__file__", ".."))
    sys.path.append(root)
    from modules import open_digraph as od


class InitTest(unittest.TestCase):
    def test_init_node(self):
        n0 = od.node(0, 'i', {}, {1: 1})
        # n0_attrs = vars(n0)
        # print(n0_attrs)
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

    def test_node_setters_getters_copy(self):
        identity = 1
        label = "Node 1"
        parents = {2: 1, 3: 2}
        children = {4: 1, 5: 1}
        node1 = od.node(identity, label, parents.copy(), children.copy())

        node2 = od.node(0, "", {}, {})
        node2.__id = None
        node2.__label = None
        node2.__children = None
        node2.__parents = None

        (node2.set_id(identity)
            .set_label(label)
            .set_parents(parents)
            .set_children(children)
         )

        self.assertEqual(node1, node2)
        
        node = node1
        self.assertTrue(node is node1)

        node = node1.copy()
        self.assertFalse(node is node1)
        self.assertEqual(node, node1)
        
        i, l, p, c = node.get_info()
        self.assertEqual (identity, i)
        self.assertEqual (label, l)
        self.assertDictEqual (parents, p)
        self.assertDictEqual (children, c)

        self.assertEqual (identity, node.get_id())
        self.assertEqual (label, node.get_label())
        self.assertDictEqual (parents, node.get_parents())
        self.assertDictEqual (children, node.get_children())
        
        # check if the thing returned is a referance
        self.assertTrue (p is node.get_parents())
        self.assertTrue (node.get_parents() is node.get_parents())
        self.assertTrue (c is node.get_children())
        self.assertTrue (node.get_children() is node.get_children())
        p[420] = 42
        self.assertDictEqual (p, node._node__parents)
        self.assertDictEqual (p, node.get_parents())
        self.assertNotEqual (p, parents)

    def test_node_add_remove(self):
        parents = {8:8}
        children = {9:9}
        node = od.node(1, "Test Node", parents.copy(), children.copy())
        
        self.assertDictEqual(parents, node.get_parents())
        node.add_parent_id(1)
        self.assertNotEqual(parents, node.get_parents())
        self.assertDictEqual(node.get_parents(), {8:8, 1:1})
        node.add_parent_id(1)
        self.assertDictEqual(node.get_parents(), {8:8, 1:2})
        
        self.assertDictEqual(children, node.get_children())
        node.add_child_id(3)
        self.assertNotEqual(children, node.get_children())
        self.assertDictEqual(node.get_children(), {9:9, 3:1})
        node.add_child_id(3)
        self.assertDictEqual(node.get_children(), {9:9, 3:2})
        
        # node = node(1, "Test Node",{8:8, 1:2} , {9:9, 3:2})
        node.remove_parent_once(1)
        self.assertDictEqual(node.get_parents(), {8:8, 1:1})
        self.assertRaises(KeyError, node.remove_parent_once, 5)        
        node.remove_parent_once(1)
        self.assertDictEqual(node.get_parents(), {8:8})
        self.assertDictEqual(node.get_parents(), parents)

        node.remove_child_once(3)
        self.assertDictEqual(node.get_children(), {9:9, 3:1})
        self.assertRaises(KeyError, node.remove_child_once, 5)
        node.remove_child_once(3)
        self.assertDictEqual(node.get_children(), {9:9})
        self.assertDictEqual(node.get_children(), children)
        
        self.assertRaises(KeyError, node.remove_parent_id, 5)  
        node.remove_parent_id(8)
        self.assertDictEqual(node.get_parents(), {})
        self.assertRaises(KeyError, node.remove_child_id, 5)  
        node.remove_child_id(9)
        self.assertDictEqual(node.get_children(), {})
    
    def test_open_dig(self):
        g = od.open_digraph.empty()
        self.assertEqual(g._open_digraph__inputs, [])
        self.assertEqual(g._open_digraph__outputs, [])
        self.assertEqual(g._open_digraph__nodes, {})
        
        nodein = od.node(0, "in", {}, {1:1})
        node1 = od.node(1, "uno", {2:1}, {3:1})
        node2 = od.node(2, "dos", {1:1}, {3:1})
        node3 = od.node(3, "tre", {1:1}, {2:1})
        nodeout = od.node(5, "end", {3:1}, {})
        inputs = [0]
        outputs = [5]
        nodes = [nodein, node1, node2, node3, nodeout]
        g = od.open_digraph(inputs.copy(), outputs.copy(), nodes.copy())
        
        self.assertEqual(inputs, g.get_input_ids())
        self.assertEqual(outputs, g.get_output_ids())
        self.assertEqual({n.get_id():n for n in nodes}, g.get_id_node_map())
        
        self.assertEqual(g.get_node_by_id(2), node2)
        self.assertEqual(g.get_nodes_by_ids([1,2,3]), [node1, node2, node3])
        
        self.assertRaises(KeyError, g.get_node_by_id, 10)
        self.assertRaises(KeyError, g.get_nodes_by_ids, [1,2,10])
        
        self.assertEqual(g.get_node_ids(), [0,1,2,3,5])
        self.assertEqual(g.get_nodes(), [nodein, node1, node2,node3, nodeout])
        
        i, o, n = g.get_info()
        self.assertEqual(i, g.get_input_ids())
        self.assertEqual(o, g.get_output_ids())
        self.assertEqual(n, g.get_id_node_map())
        
        for k, nod in g.get_id_node_map().items():
            self.assertEqual(k, nod.get_id())

    def test_adding_removing(self):
        nodein = od.node(0, "in", {}, {1:1})
        node1 = od.node(1, "uno", {2:1}, {3:1})
        node2 = od.node(2, "dos", {1:1}, {})
        node3 = od.node(3, "tre", {1:1}, {})
        nodeout = od.node(5, "end", {3:1}, {})
        inputs = []
        outputs = []
        nodes = [nodein, node1, node2, node3, nodeout]
        g = od.open_digraph(inputs.copy(), outputs.copy(), nodes)
        ogg = g
        g = g.copy()
        
        id = g.new_id()
        self.assertTrue(id not in [0,1,2,3,5])
        
        added_node = od.node(id, "add", {}, {})
        id_added = g.add_node("add", {}, {})
        self.assertEqual(id, id_added)
        self.assertNotEqual(g,ogg)
        self.assertEqual(g.get_nodes(), nodes + [added_node])
        
        g.add_input_id(0)
        g.add_output_id(5)
        self.assertEqual([0], g.get_input_ids())
        self.assertEqual([5], g.get_output_ids())
        
        g.add_edge(2,3)
        srcnode = g.get_node_by_id(2)
        tgtnode = g.get_node_by_id(3)
        self.assertTrue(3 in srcnode.get_children())
        self.assertTrue(srcnode.get_children()[3] == 1)
        self.assertTrue(2 in tgtnode.get_parents())
        self.assertTrue(tgtnode.get_parents()[2] == 1)
        self.assertRaises(KeyError, g.add_edge, 69, 3)
        self.assertRaises(KeyError, g.add_edge, 2, 69)
        
        g.add_edges([(2,3),(3,2)])
        self.assertTrue(srcnode.get_children()[3] == 2)
        self.assertTrue(tgtnode.get_parents()[2] == 2)
        self.assertTrue(3 in srcnode.get_parents())
        self.assertTrue(2 in tgtnode.get_children())
        self.assertTrue(srcnode.get_parents()[3] == 1)
        self.assertTrue(tgtnode.get_children()[2] == 1)
        
        self.assertTrue(id_added in g)
        g.remove_node_by_id(id_added)
        self.assertFalse(id_added in g)
        
        srcnode = g.get_node_by_id(2)
        tgtnode = g.get_node_by_id(3)
        g.remove_edge(2,3)
        self.assertTrue(srcnode.get_children()[3] == 1)
        self.assertTrue(tgtnode.get_parents()[2] == 1)
        
        self.assertTrue(g.is_well_formed())
        
        g.remove_edges([(2,3),(3,2)])
        g.remove_input_id(0)
        g.remove_output_id(5)
        self.assertEqual(g, ogg)
        
        
        

if __name__ == '__main__':  # the following code is called only when
    unittest.main(verbosity=2)
