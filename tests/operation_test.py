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


class OperationTest(unittest.TestCase):
    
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

if __name__ == '__main__':  # the following code is called only when
    unittest.main(verbosity=2)
    
