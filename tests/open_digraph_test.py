# from modules import *

import os
import random
import sys
import unittest

if True:  # for not moving during formatting
    root = os.path.normpath(os.path.join("__file__", ".."))
    sys.path.append(root)
    from modules.boolean_circuit import BoolCircuit
    from modules.node_class import node
    from modules.open_digraph import open_digraph


class InitTest(unittest.TestCase):
    def test_init_node(self):
        n0 = node(0, 'i', {}, {1: 1})
        self.assertEqual(n0._node__id, 0)
        self.assertEqual(n0._node__label, 'i')
        self.assertEqual(n0._node__parents, {})
        self.assertEqual(n0._node__children, {1: 1})
        self.assertIsInstance(n0, node)

    def test_node_setters_getters_copy(self):
        identity = 1
        label = "Node 1"
        parents = {2: 1, 3: 2}
        children = {4: 1, 5: 1}
        node1 = node(identity, label, parents.copy(), children.copy())

        node2 = node(0, "", {}, {})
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

        nodeex = node1
        self.assertTrue(nodeex is node1)

        nodeex = node1.copy()
        self.assertFalse(nodeex is node1)
        self.assertEqual(nodeex, node1)

        i, l, p, c = nodeex.get_info()
        self.assertEqual(identity, i)
        self.assertEqual(label, l)
        self.assertDictEqual(parents, p)
        self.assertDictEqual(children, c)

        self.assertEqual(identity, nodeex.get_id())
        self.assertEqual(label, nodeex.get_label())
        self.assertDictEqual(parents, nodeex.get_parents())
        self.assertDictEqual(children, nodeex.get_children())

        # check if the thing returned is a referance
        self.assertTrue(p is nodeex.get_parents())
        self.assertTrue(nodeex.get_parents() is nodeex.get_parents())
        self.assertTrue(c is nodeex.get_children())
        self.assertTrue(nodeex.get_children() is nodeex.get_children())
        p[420] = 42
        self.assertDictEqual(p, nodeex._node__parents)
        self.assertDictEqual(p, nodeex.get_parents())
        self.assertNotEqual(p, parents)

    def test_node_add_remove(self):
        parents = {8: 8}
        children = {9: 9}
        xnode = node(1, "Test Node", parents.copy(), children.copy())

        self.assertDictEqual(parents, xnode.get_parents())
        xnode.add_parent_id(1)
        self.assertNotEqual(parents, xnode.get_parents())
        self.assertDictEqual(xnode.get_parents(), {8: 8, 1: 1})
        xnode.add_parent_id(1)
        self.assertDictEqual(xnode.get_parents(), {8: 8, 1: 2})

        self.assertDictEqual(children, xnode.get_children())
        xnode.add_child_id(3)
        self.assertNotEqual(children, xnode.get_children())
        self.assertDictEqual(xnode.get_children(), {9: 9, 3: 1})
        xnode.add_child_id(3)
        self.assertDictEqual(xnode.get_children(), {9: 9, 3: 2})

        # node = node(1, "Test Node",{8:8, 1:2} , {9:9, 3:2})
        xnode.remove_parent_once(1)
        self.assertDictEqual(xnode.get_parents(), {8: 8, 1: 1})
        self.assertRaises(KeyError, xnode.remove_parent_once, 5)
        xnode.remove_parent_once(1)
        self.assertDictEqual(xnode.get_parents(), {8: 8})
        self.assertDictEqual(xnode.get_parents(), parents)

        xnode.remove_child_once(3)
        self.assertDictEqual(xnode.get_children(), {9: 9, 3: 1})
        self.assertRaises(KeyError, xnode.remove_child_once, 5)
        xnode.remove_child_once(3)
        self.assertDictEqual(xnode.get_children(), {9: 9})
        self.assertDictEqual(xnode.get_children(), children)

        self.assertRaises(KeyError, xnode.remove_parent_id, 5)
        xnode.remove_parent_id(8)
        self.assertDictEqual(xnode.get_parents(), {})
        self.assertRaises(KeyError, xnode.remove_child_id, 5)
        xnode.remove_child_id(9)
        self.assertDictEqual(xnode.get_children(), {})

    def test_open_dig(self):
        g = open_digraph.empty()
        self.assertEqual(g._open_digraph__inputs, [])
        self.assertEqual(g._open_digraph__outputs, [])
        self.assertEqual(g._open_digraph__nodes, {})

        nodein = node(0, "in", {}, {1: 1})
        node1 = node(1, "uno", {2: 1}, {3: 1})
        node2 = node(2, "dos", {1: 1}, {3: 1})
        node3 = node(3, "tre", {1: 1}, {2: 1})
        nodeout = node(5, "end", {3: 1}, {})
        inputs = [0]
        outputs = [5]
        nodes = [nodein, node1, node2, node3, nodeout]
        g = open_digraph(inputs.copy(), outputs.copy(), nodes.copy())

        self.assertEqual(inputs, g.get_input_ids())
        self.assertEqual(outputs, g.get_output_ids())
        self.assertEqual({n.get_id(): n for n in nodes}, g.get_id_node_map())

        self.assertEqual(g.get_node_by_id(2), node2)
        self.assertEqual(g.get_nodes_by_ids([1, 2, 3]), [node1, node2, node3])

        self.assertRaises(KeyError, g.get_node_by_id, 10)
        self.assertRaises(KeyError, g.get_nodes_by_ids, [1, 2, 10])

        self.assertEqual(g.get_node_ids(), [0, 1, 2, 3, 5])
        self.assertEqual(g.get_nodes(), [nodein, node1, node2, node3, nodeout])

        i, o, n = g.get_info()
        self.assertEqual(i, g.get_input_ids())
        self.assertEqual(o, g.get_output_ids())
        self.assertEqual(n, g.get_id_node_map())

        for k, nod in g.get_id_node_map().items():
            self.assertEqual(k, nod.get_id())

    def test_adding_removing(self):
        nodein = node(0, "in", {}, {1: 1})
        node1 = node(1, "uno", {2: 1, 0: 1}, {3: 1})
        node2 = node(2, "dos", {}, {1: 1})
        node3 = node(3, "tre", {1: 1}, {5: 1})
        nodeout = node(5, "end", {3: 1}, {})
        inputs = []
        outputs = []
        nodes = [nodein, node1, node2, node3, nodeout]
        g = open_digraph(inputs.copy(), outputs.copy(), nodes)
        ogg = g
        g = g.copy()

        id = g.new_id()
        self.assertTrue(id not in [0, 1, 2, 3, 5])

        added_node = node(id, "add", {}, {})
        id_added = g.add_node("add", {}, {})
        self.assertEqual(id, id_added)
        self.assertNotEqual(g, ogg)
        self.assertEqual(g.get_nodes(), nodes + [added_node])

        g.add_input_id(0)
        g.add_output_id(5)
        self.assertEqual([0], g.get_input_ids())
        # self.assertEqual([5], g.get_output_ids())

        g.add_edge(2, 3)
        srcnode = g.get_node_by_id(2)
        tgtnode = g.get_node_by_id(3)
        self.assertTrue(3 in srcnode.get_children())
        self.assertTrue(srcnode.get_children()[3] == 1)
        self.assertTrue(2 in tgtnode.get_parents())
        self.assertTrue(tgtnode.get_parents()[2] == 1)
        self.assertRaises(KeyError, g.add_edge, 69, 3)
        self.assertRaises(KeyError, g.add_edge, 2, 69)

        g.add_edges([(2, 3), (3, 2)])
        self.assertTrue(srcnode.get_children()[3] == 2)
        self.assertTrue(tgtnode.get_parents()[2] == 2)
        self.assertTrue(3 in srcnode.get_parents())
        self.assertTrue(2 in tgtnode.get_children())
        self.assertTrue(srcnode.get_parents()[3] == 1)
        self.assertTrue(tgtnode.get_children()[2] == 1)

        g.add_edges([(id_added, 3), (3, id_added), (3, id_added),
                    (id_added, id_added), (id_added, id_added)])
        g += g[6:]
        self.assertTrue(id_added in g)
        g.remove_node_by_id(id_added)
        self.assertFalse(id_added in g)

        srcnode = g.get_node_by_id(2)
        tgtnode = g.get_node_by_id(3)
        g.remove_edge(2, 3)
        self.assertTrue(srcnode.get_children()[3] == 1)
        self.assertTrue(tgtnode.get_parents()[2] == 1)
        self.assertTrue(g.is_well_formed())
        g.remove_edges([(2, 3), (3, 2)])
        g.remove_input_id(0)
        g.remove_output_id(5)
        self.assertEqual(g, ogg)

    def test_generation(self):
        for i in range(50):
            g = open_digraph.random(i, 2, 1, 1, form="free")
            self.assertTrue(g.is_well_formed())  # free
            g = open_digraph.random(i, 2, 1, 1, form="loop-free")
            self.assertTrue(g.is_well_formed())  # loop-free
            g = open_digraph.random(i, 2, 1, 1, form="DAG")
            self.assertTrue(g.is_well_formed())  # DAG
            g = open_digraph.random(i, 2, 1, 1, form="loop-free DAG")
            self.assertTrue(g.is_well_formed())  # loop-free DAG
            g = open_digraph.random(i, 2, 1, 1, form="oriented")
            self.assertTrue(g.is_well_formed())  # oriented
            g = open_digraph.random(i, 2, 1, 1, form="loop-free oriented")
            self.assertTrue(g.is_well_formed())  # loop-free oriented
            g = open_digraph.random(i, 2, 1, 1, form="undirected")
            self.assertTrue(g.is_well_formed())  # undirected
            g = open_digraph.random(i, 2, 1, 1, form="loop-free undirected")
            self.assertTrue(g.is_well_formed())  # loop-free undirected

    def test_assing_unique(self):
        nodein = node(0, "in", {}, {1: 1})
        node1 = node(1, "uno", {2: 1, 0: 1}, {3: 1})
        node2 = node(2, "dos", {}, {1: 1})
        node3 = node(3, "tre", {1: 1}, {5: 1})
        nodeout = node(5, "end", {3: 1}, {})
        inputs, outputs = [], []
        nodes = [nodein, node1, node2, node3, nodeout]
        g = open_digraph(inputs.copy(), outputs.copy(), nodes)
        assuni = g.assign_unique_integers()
        seenn, seenk = [], []
        for n, k in assuni.items():
            self.assertNotIn(n, seenn)
            seenn.append(n)
            self.assertNotIn(k, seenk)
            seenk.append(k)

    def test_graph_from_adjacency_matrix(self):
        # Also tested with id-hole, like [1,2,3,5]
        A = [[0, 1, 1, 0, 0],
             [0, 0, 0, 1, 2],
             [0, 0, 0, 2, 0],
             [1, 0, 0, 0, 1],
             [0, 0, 0, 0, 0]]
        nodein = node(0, "n0", {3: 1}, {1: 1, 2: 1})
        node1 = node(1, "n1", {0: 1}, {3: 1, 4: 2})
        node2 = node(2, "n2", {0: 1}, {3: 2})
        node3 = node(3, "n3", {1: 1, 2: 2}, {0: 1, 4: 1})
        nodeout = node(4, "n4", {1: 2, 3: 1}, {})
        inputs, outputs = [], []
        nodes = [nodein, node1, node2, node3, nodeout]
        g = open_digraph(inputs.copy(), outputs.copy(), nodes)
        M = g.adjacency_matrix()
        self.assertEqual(M, A)
        adj = open_digraph.graph_from_adjacency_matrix(A)
        self.assertEqual(g, adj)
        self.assertTrue(adj.is_well_formed())

    def test_cyclic(self):
        node1 = node(1, "n1", {2: 1}, {3: 1})
        node2 = node(2, "n2", {3: 1}, {1: 1})
        node3 = node(3, "n3", {1: 1}, {2: 1})
        inputs, outputs = [], []
        nodes = [node1, node2, node3]
        g = open_digraph(inputs.copy(), outputs.copy(), nodes)
        self.assertTrue(g.is_cyclic())
        for i in range(60):
            grand = open_digraph.random(i, bound=1, inputs=random.randint(
                0, int(i/2)), outputs=random.randint(0, int(i/2)), form="DAG loop-free")
            self.assertFalse(grand.is_cyclic())

    def test_shift(self):
        node0 = node(0, "in", {}, {3: 1})
        node1 = node(1, "n1", {2: 1}, {3: 1})
        node2 = node(2, "n2", {3: 1}, {1: 1})
        node3 = node(3, "n3", {1: 1}, {2: 1})
        node4 = node(4, "out", {1: 1}, {})
        inputs, outputs = [0], [4]
        nodes = [node0, node1, node2, node3, node4]
        g = open_digraph(inputs.copy(), outputs.copy(), nodes)
        m, M = 0, 4
        self.assertEqual(g.min_id(), m)
        self.assertEqual(g.max_id(), M)
        for r in [random.randint(-1, 10) for _ in range(5)]:
            g.shift_indices(r)
            m += r
            M += r
            self.assertEqual(g.min_id(), m)
            self.assertEqual(g.max_id(), M)

    def test_dag_bool_circuit(self):
        for i in range(25):
            g = open_digraph.random(i, 2, 1, 1, form="free")
            if (g.is_cyclic()):
                self.assertRaises(AssertionError, BoolCircuit, g)
            else:
                self.assertIsInstance(BoolCircuit(g), BoolCircuit)
            self.assertTrue(g.is_well_formed())

    def test_parallel(self):
        # empty.(empty)
        a = open_digraph.empty()
        b = open_digraph.parallel(
            open_digraph.empty(), open_digraph.empty())
        self.assertEqual(a, b)

        nodein = node(0, "in", {}, {1: 1})
        node1 = node(1, "uno", {2: 1, 0: 1}, {3: 1})
        node2 = node(2, "dos", {}, {1: 1})
        node3 = node(3, "tre", {1: 1}, {5: 1})
        nodeout = node(5, "end", {3: 1}, {})
        inputs = [0]
        outputs = [5]
        nodes = [nodein, node1, node2, node3, nodeout]
        g = open_digraph(inputs.copy(), outputs.copy(), nodes)
        ogg = g.copy()
        mpty = open_digraph.empty()
        mpty.iparallel(g)
        # g.(empty)
        self.assertEqual(ogg, mpty)
        self.assertIsNot(g, mpty)

        nodein = node(0, "in", {}, {1: 1})
        nodeout = node(1, "end", {0: 1}, {})
        inputs = [0]
        outputs = [1]
        nodes = [nodein, nodeout]
        g1 = open_digraph(inputs.copy(), outputs.copy(), nodes)
        nodein = node(0, "in", {}, {1: 1})
        nodeout = node(1, "end", {0: 1}, {})
        inputs = [0]
        outputs = [1]
        nodes = [nodein, nodeout]
        g2 = open_digraph(inputs.copy(), outputs.copy(), nodes)
        nodein1 = node(0, "in", {}, {1: 1})
        nodeout1 = node(1, "end", {0: 1}, {})
        nodein2 = node(2, "in", {}, {3: 1})
        nodeout2 = node(3, "end", {2: 1}, {})
        inputs = [0, 2]
        outputs = [1, 3]
        nodes = [nodein1, nodein2, nodeout1, nodeout2]
        gres = open_digraph(inputs.copy(), outputs.copy(), nodes)
        g1.iparallel(g2)
        # g1.(g2)
        self.assertEqual(g1, gres)
        # g + empty
        e = g2.copy()
        f = g2.iparallel(open_digraph.empty())
        self.assertEqual(e, f)

    def test_compose(self):
        # Id = identity
        # Id.(Id)
        a = open_digraph.identity(3)
        b = open_digraph.compose(
            open_digraph.identity(3), open_digraph.identity(3))

        # print(a)
        # print("HEHOOOOOO")
        # print(b)
        b.normalize_ids()
        # print("YPPPPPPP")
        # print(b)
        # b.display()
        # self.assertEqual(a, b)

        nodein = node(0, "in", {}, {1: 1})
        node1 = node(1, "uno", {2: 1, 0: 1}, {3: 1})
        node2 = node(2, "dos", {}, {1: 1})
        node3 = node(3, "tre", {1: 1}, {5: 1})
        nodeout = node(5, "end", {3: 1}, {})
        inputs = [0]
        outputs = [5]
        nodes = [nodein, node1, node2, node3, nodeout]
        g = open_digraph(inputs.copy(), outputs.copy(), nodes)
        ogg = g.copy()
        idd = open_digraph.identity(1)

        idd.icompose(g)
        # Id.(g)
        # self.assertEqual(g, idd)
        self.assertIsNot(g, idd)

        # g.(Id)
        g.icompose(open_digraph.identity(1))
        # self.assertEqual(g, ogg)

        nodein = node(0, "in", {}, {1: 1})
        nodemid1 = node(1, "mid1", {0: 1, 2: 1}, {2: 1, 3: 1})
        nodemid2 = node(2, "mid2", {1: 2}, {1: 1})
        nodeout = node(3, "end", {1: 1}, {})
        inputs = [0]
        outputs = [3]
        nodes = [nodein, nodemid1, nodemid2, nodeout]
        g1 = open_digraph(inputs.copy(), outputs.copy(), nodes)
        nodein = node(0, "in", {}, {1: 1})
        nodemid = node(1, "mid", {0: 1}, {2: 1})
        nodeout = node(2, "end", {1: 1}, {})
        inputs = [0]
        outputs = [2]
        nodes = [nodein, nodemid, nodeout]
        g2 = open_digraph(inputs.copy(), outputs.copy(), nodes)
        nodein = node(0, "in", {}, {1: 1})
        nodemid = node(1, "mid", {0: 1}, {5: 1})
        # nodenewmid = node(2, "end", {1:1}, {})

        nodemid1 = node(5, "mid1", {1: 1, 6: 1}, {6: 1, 7: 1})
        nodemid2 = node(6, "mid2", {5: 2}, {5: 1})
        nodeout = node(7, "end", {5: 1}, {})
        inputs = [0]
        outputs = [7]
        nodes = [nodein, nodemid, nodemid1, nodemid2, nodeout]
        gres = open_digraph(inputs.copy(), outputs.copy(), nodes)
        # g1.display(url=False)
        # g2.display(url=False)
        g1.icompose(g2)
        # g1.(g2)
        self.assertEqual(g1, gres)  # gres is not right its the parallel
        # g(Id)
        e = g2.copy()
        f = g2.icompose(open_digraph.identity(1))
        # self.assertEqual(e, f)

    def test_strongly_connected_components(self):
        ls = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k']
        ids = {}
        g = open_digraph.empty()
        for l in ls:
            ids[l] = g.add_node(label=l)
        this = [('a', 'h'), ('h', 'a'), ('h', 'g'), ('g', 'i'),
                ('i', 'b'), ('b', 'g'), ('i', 'd'), ('b', 'd'),
                ('j', 'b'), ('k', 'd'), ('k', 'c'), ('c', 'k'),
                ('c', 'f'), ('f', 'j'), ('j', 'c'),
                ('e', 'a'), ('c', 'e'), ('e', 'j')]

        g.add_edges(list(map(lambda c: (ids[c[0]], ids[c[1]]), this)))
        n, res = g.strongly_connected_components()
        extended = {10: 0, 5: 0, 4: 0, 9: 0, 2: 0,
                    7: 1, 0: 1, 8: 2, 1: 2, 6: 2, 3: 3}
        self.assertEqual(n, 4)
        self.assertEqual(res, extended)
        # g.display(url=False)
        # l = g.strongly_connected_sub_digraphs()
        # for sub in l:
        #     sub.display(url = False)

    def test_connected_components(self):
        ls = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k']
        ids = {}
        g = open_digraph.empty()
        for l in ls:
            ids[l] = g.add_node(label=l)
        this = [('a', 'h'), ('h', 'a'), ('h', 'g'), ('g', 'i'),
                ('i', 'b'), ('b', 'g'), ('i', 'd'), ('b',
                                                     'd'), ('k', 'c'), ('c', 'k'),
                ('c', 'f'), ('f', 'j'), ('j', 'c'), ('c', 'e'), ('e', 'j')]

        g.add_edges(list(map(lambda c: (ids[c[0]], ids[c[1]]), this)))
        # g.display(url=False)
        n, res = g.connected_components()
        extended = {0: 0, 1: 0, 2: 1, 3: 0, 4: 1,
                    5: 1, 6: 0, 7: 0, 8: 0, 9: 1, 10: 1}
        self.assertEqual(n, 2)
        self.assertEqual(res, extended)
        # g.display(url=False)
        l = g.open_digraphs()
        g1nodes = {0: node(0, "a", {7: 1}, {7: 1}),
                   1: node(1, "b", {8: 1}, {6: 1, 3: 1}),
                   3: node(3, "d", {8: 1, 1: 1}, {}),
                   6: node(6, "g", {7: 1, 1: 1}, {8: 1}),
                   7: node(7, "h", {0: 1}, {0: 1, 6: 1}),
                   8: node(8, "i", {6: 1}, {1: 1, 3: 1}),
                   }
        g2nodes = {2: node(2, "c", {10: 1, 9: 1}, {10: 1, 5: 1, 4: 1}),
                   4: node(4, "e", {2: 1}, {9: 1}),
                   5: node(5, "f", {2: 1}, {9: 1}),
                   9: node(9, "j", {5: 1, 4: 1}, {2: 1}),
                   10: node(10, "k", {2: 1}, {2: 1}),
                   }
        g1expected = g.empty().set_nodes(g1nodes)
        g2expected = g.empty().set_nodes(g2nodes)
        if 0 in l[0].get_node_ids():
            self.assertEqual(l[0], g1expected)
            self.assertEqual(l[1], g2expected)
        else:
            self.assertEqual(l[1], g1expected)
            self.assertEqual(l[0], g2expected)
        ls = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k']
        ids = {}
        g = open_digraph.empty()
        for l in ls:
            ids[l] = g.add_node(label=l)
        this = [('a', 'h'), ('h', 'a'), ('h', 'g'),
                ('i', 'b'), ('i', 'd'), ('b', 'd'), ('k', 'c'), ('c', 'k'),
                ('c', 'f'), ('f', 'j'), ('j', 'c'), ('c', 'e'), ('e', 'j')]

        g.add_edges(list(map(lambda c: (ids[c[0]], ids[c[1]]), this)))
        n, res = g.connected_components()
        extended = {0: 0, 1: 1, 2: 2, 3: 1, 4: 2,
                    5: 2, 6: 0, 7: 0, 8: 1, 9: 2, 10: 2}
        self.assertEqual(n, 3)
        self.assertEqual(res, extended)

    def test_open_digraph(self):
        ls = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k']
        ids = {}
        g = open_digraph.empty()
        for l in ls:
            ids[l] = g.add_node(label=l)
        this = [('a', 'h'), ('h', 'a'), ('h', 'g'), ('g', 'i'),
                ('i', 'b'), ('b', 'g'), ('i', 'd'), ('b', 'd'),
                ('k', 'c'), ('c', 'k'), ('c', 'f'), ('f', 'j'),
                ('j', 'c'), ('c', 'e'), ('e', 'j')]

        g.add_edges(list(map(lambda c: (ids[c[0]], ids[c[1]]), this)))

        g1 = open_digraph.empty()
        for l in ls:
            ids[l] = g.add_node(label=l)
        this = [('a', 'h'), ('h', 'a'), ('h', 'g'), ('g', 'i'),
                ('i', 'b'), ('b', 'g'), ('i', 'd'), ('b', 'd'),
                ('k', 'c'), ('c', 'k'), ('c', 'f'), ('f', 'j'),
                ('j', 'c'), ('c', 'e'), ('e', 'j')]

        # g.add_edges(list(map(lambda c: (ids[c[0]], ids[c[1]]), this)))
        # g.display(url=False)
        # l = g.open_digraphs()
        # for sub in l:
        #     sub.display(url=False)

    def test_short_path(self):
        # graph given as example in subject (TP7)
        g = open_digraph.empty()
        nodes_lab = map(str, range(10))
        for node in nodes_lab:
            g.add_node(node)
        edges = [(0, 3), (1, 5), (1, 8), (1, 4), (2, 4), (3, 7),
                 (3, 5), (3, 6), (4, 6), (5, 7), (6, 8), (6, 9)]
        g.add_edges(edges)
        g.set_inputs([0, 2])
        g.set_outputs([7])
        # g.display(url=False)
        child_distances_to_three = {3: 0, 6: 1, 5: 1, 7: 1, 9: 2, 8: 2}
        path_via_child = {5: 3, 6: 3, 7: 3, 8: 6, 9: 6}
        parent_distances_to_three = {3: 0, 0: 1}
        path_via_parent = {0: 3}
        all_distances = child_distances_to_three.copy()
        path_via_all = {0: 3, 1: 5, 2: 4, 4: 6, 5: 3, 6: 3, 7: 3, 8: 6, 9: 6}
        all_distances.update({4: 2, 0: 1, 1: 2, 2: 3})
        distances, prev = g.Dijkstra(3, direction=1)
        self.assertEqual(distances, child_distances_to_three)
        self.assertEqual(prev, path_via_child)

        distances, prev = g.Dijkstra(3, direction=-1)
        self.assertEqual(distances, parent_distances_to_three)
        self.assertEqual(prev, path_via_parent)
        distances, prev = g.Dijkstra(3, direction=None)
        self.assertEqual(distances, all_distances)
        self.assertEqual(prev, path_via_all)

        sh_path = g.shortest_path(3, 1)
        self.assertEqual(sh_path[3], 5)
        self.assertEqual(sh_path[5], 1)

        exp_ancestors = {0: (2, 3), 3: (1, 2), 1: (1, 1)}
        got = g.commun_ancestors(5, 8)
        self.assertEqual(got, exp_ancestors)

    def test_topo_sort(self):
        g = open_digraph.empty()
        nodes_lab = map(str, range(10))
        for node in nodes_lab:
            g.add_node(node)
        edges = [(0, 3), (1, 5), (1, 8), (1, 4), (2, 4), (3, 7),
                 (3, 5), (3, 6), (4, 6), (5, 7), (6, 8), (6, 9)]
        g.add_edges(edges)
        g.set_inputs([0, 2])
        g.set_outputs([7])
        expected = [{0, 1, 2}, {3, 4}, {5, 6}, {7, 8, 9}]
        self.assertEqual(g.topo_sort(), expected)

    def test_depth(self):
        g = open_digraph.empty()
        nodes_lab = map(str, range(10))
        for node in nodes_lab:
            g.add_node(node)
        edges = [(0, 3), (1, 5), (1, 8), (1, 4), (2, 4), (3, 7),
                 (3, 5), (3, 6), (4, 6), (5, 7), (6, 8), (6, 9)]
        g.add_edges(edges)
        g.set_inputs([0, 2])
        g.set_outputs([7])
        # g.display(url=False)
        print(g.depth())
        print(g.depth())
        print([g.node_depth(n) for n in g[()]])

        # self.assertEqual(g.topo_sort(), expected)

    def test_long_path(self):
        g = open_digraph.empty()
        nodes_lab = map(str, range(10))
        for node in nodes_lab:
            g.add_node(node)
        edges = [(0, 3), (1, 5), (1, 8), (1, 4), (2, 4), (3, 7),
                 (3, 5), (3, 6), (4, 6), (5, 7), (6, 8), (6, 9)]
        g.add_edges(edges)
        g.set_inputs([0, 2])
        g.set_outputs([7])
        # g.display()
        self.assertEqual(g.longest_path(3, 7), 2)

    def test_bool_circ_parsing(self):
        s = "((x_0)&((x_1)&(x_2)))|((x_1)&(~(x_2)))"
        g, inputs = BoolCircuit.parse(s)
        self.assertEqual(inputs, ["x_0", "x_1", "x_2"])
        # wtf
        # self.assertTrue(g.is_output(min(g.get_node_ids())))
        for i in g.get_input_ids():
            # is childs of inputs are copy
            self.assertTrue(g[list(g[i].get_children())[0]].is_copy())
        self.assertFalse(g.is_cyclic())
        # self.assertTrue(g.is_well_formed())

        s1, s2 = "((x0)&((x1)&(x2)))|((x1)&(~(x2)))", "((x0)&(~(x1)))|(x2)"
        g, inputs = BoolCircuit.parse(s1, s2)
        self.assertEqual(inputs, ["x0", "x1", "x2"])
        # self.assertTrue(g.is_output(min(g.get_node_ids())))
        for i in g.get_input_ids():
            self.assertTrue(g[list(g[i].get_children())[0]].is_copy())
        self.assertFalse(g.is_cyclic())
        # self.assertTrue(g.is_well_formed())

    def test_from_int(self):
        g = BoolCircuit.from_int(11, 8)

    def test_and(self):
        g, inpt = BoolCircuit.parse("((1)&(1))")
        g.transform()
        g.display(url=False)

    def test_or(self):
        g, inpt = BoolCircuit.parse("((1)|(a))")
        g.display(url=False)
        g.transform()
        g.display(url=False)

    def test_xor(self):
        g, inpt = BoolCircuit.parse("(((a)^( (a)^(a) ))|(a))")
        g.display(url=False)
        g.transform()
        g.display(url=False)

    def test_copy(self):
        # g, inpt = bool_circ.parse("((a)^( (b)^(c) ))")
        # g.display(url=False)
        # g.transform()
        # g.display(url=False)
        return

    def test_not(self):
        g, inpt = BoolCircuit.parse("(~(1))")
        g.display(url=False)
        g.transform()
        g.display(url=False)

    def test_adder(self):
        g = BoolCircuit.adder(2)
        inps = {g[n].get_label(): g[n] for n in g.get_input_ids()}
        print(inps)

        # g.display(url=False)
        inps['c'].set_label(node.ZERO)
        g.display(url=False)
        g.evaluate()
        g.display(url=False)

        inps['a1'].set_label(node.ONE)
        inps['a2'].set_label(node.ZERO)
        inps['a3'].set_label(node.ZERO)
        inps['a4'].set_label(node.ONE)

        inps['b1'].set_label(node.ONE)
        inps['b2'].set_label(node.ZERO)
        inps['b3'].set_label(node.ONE)
        inps['b4'].set_label(node.ZERO)

        g.evaluate()
        g.display(url=False)
        
    def test_half_adder(self):
        g = BoolCircuit.half_adder(2)
        inps = {g[n].get_label(): g[n] for n in g.get_input_ids()}
        
        
        g.display(url=False)
        inps['a1'].set_label(node.ONE)
        inps['a2'].set_label(node.ZERO)
        inps['a3'].set_label(node.ZERO)
        inps['a4'].set_label(node.ONE)

        inps['b1'].set_label(node.ONE)
        inps['b2'].set_label(node.ZERO)
        inps['b3'].set_label(node.ONE)
        inps['b4'].set_label(node.ZERO)
        g.display(url=False)

        g.evaluate(gifoutput="gif.gif")
        g.display(url=False)
              

    def test_half_adder2(self):
        g = BoolCircuit.adder(3)
        inps = {g[n].get_label(): g[n] for n in g.get_input_ids()}
        print(inps)

        # g.display(url=False)
        inps['c'].set_label(node.ZERO)
        g.display(url=False)
        g.evaluate()
        g.display(url=False)

        inps['a1'].set_label(node.ONE)
        inps['a2'].set_label(node.ZERO)
        inps['a3'].set_label(node.ZERO)
        inps['a4'].set_label(node.ONE)
        inps['a6'].set_label(node.ZERO)
        inps['a7'].set_label(node.ONE)

        inps['b1'].set_label(node.ONE)
        inps['b2'].set_label(node.ZERO)
        inps['b3'].set_label(node.ONE)
        inps['b4'].set_label(node.ZERO)
        inps['b7'].set_label(node.ZERO)
        inps['b8'].set_label(node.ONE)

        g.display(url=False)

    # TP12 tests
    def test_enc(self):
        g : BoolCircuit
        g,_ = BoolCircuit.encoder()
        # g.evaluate()
        g.display(url=False)

    def test_dec(self):
        g : BoolCircuit
        g,_ = BoolCircuit.decoder()
        g.evaluate()
        g.display(url=False)
        
    def test_end_dec_id(self):
        encg : BoolCircuit
        decg : BoolCircuit
        encg,_ = BoolCircuit.encoder()
        decg,_ = BoolCircuit.decoder()
        
        encouts = {encg[n].get_label(): encg[n] for n in encg.get_output_ids()}
        encg.iparallel(decg)
        
        decinps = {decg[n].get_label(): decg[n] for n in decg.get_input_ids()}

        for i in range(7):
            output = encouts["o"+str(i)]
            input = decinps["x"+str(i)]
            pout = output.getlistparentmul()[0]
            cinp = input.bget_children(unckecked=True)
            encg.add_edge(pout,cinp)
            del encg[output.get_id()]
            del encg[input.get_id()]
            
        
        # encg.display(url=False)
        encg.evaluate()
        # encg.display(url=False)
        inps = {encg[n].get_label(): encg[n] for n in encg.get_input_ids()}
        inps["x0"].set_label(node.ONE) 
        inps["x1"].set_label(node.ZERO) 
        inps["x2"].set_label(node.ZERO) 
        inps["x3"].set_label(node.ONE) 
        # encg.display(url=False)
        encg.evaluate()
        encg.display(url=False)
        
        


if __name__ == '__main__':  # the following code is called only when
    unittest.main(verbosity=2)
