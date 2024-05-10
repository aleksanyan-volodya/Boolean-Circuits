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


class AddersTest(unittest.TestCase):
    def test_from_int(self):
        print("test visuel")
        g = BoolCircuit.from_int(11, 8)
        # g.display()

    def test_and(self):
        print("test visuel")
        g, inpt = BoolCircuit.parse("((1)&(1))")
        g.evaluate()
        # g.display(url=False)

    def test_or(self):
        print("test visuel")
        g, inpt = BoolCircuit.parse("((1)|(a))")
        # g.display(url=False)
        g.evaluate()
        # g.display(url=False)

    def test_xor(self):
        print("test visuel")
        g, inpt = BoolCircuit.parse("(((a)^( (a)^(a) ))|(a))")
        # g.display(url=False)
        g.evaluate()
        # g.display(url=False)

    def test_copy(self):
        print("test visuel")
        g, inpt = BoolCircuit.parse("((a)^( (b)^(c) ))")
        # g.display(url=False)
        g.evaluate()
        # g.display(url=False)
        return

    def test_not(self):
        print("test visuel")
        g, inpt = BoolCircuit.parse("(~(1))")
        # g.display(url=False)
        g.evaluate()
        # g.display(url=False)



    def test_adder(self):
        print("test visuel")
        g = BoolCircuit.adder(2)
        inps = {g[n].get_label(): g[n] for n in g.get_input_ids()}
        # print(inps)

        # g.display(url=False)
        inps['c'].set_label(node.ZERO)
        # g.display(url=False)
        g.evaluate()
        # g.display(url=False)

        inps['a1'].set_label(node.ONE)
        inps['a2'].set_label(node.ZERO)
        inps['a3'].set_label(node.ZERO)
        inps['a4'].set_label(node.ONE)

        inps['b1'].set_label(node.ONE)
        inps['b2'].set_label(node.ZERO)
        inps['b3'].set_label(node.ONE)
        inps['b4'].set_label(node.ZERO)

        g.evaluate()
        # print(g.get_data())
        # g.display(url=False)
        
    def test_half_adder(self):
        print("test visuel")
        g = BoolCircuit.half_adder(2)
        inps = {g[n].get_label(): g[n] for n in g.get_input_ids()}
        
        
        # g.display(url=False)
        inps['a1'].set_label(node.ONE)
        inps['a2'].set_label(node.ZERO)
        inps['a3'].set_label(node.ZERO)
        inps['a4'].set_label(node.ONE)

        inps['b1'].set_label(node.ONE)
        inps['b2'].set_label(node.ZERO)
        inps['b3'].set_label(node.ONE)
        inps['b4'].set_label(node.ZERO)
        # g.display(url=False)

        g.evaluate()
        # g.display(url=False)
              

    def test_half_adder2(self):
        print("test visuel")
        g = BoolCircuit.half_adder(3)
        inps = {g[n].get_label(): g[n] for n in g.get_input_ids()}
        # print(inps)
        self.assertNotIn('c',inps)

        # g.display(url=False)
        g.evaluate()
        # g.display(url=False)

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

        # g.display(url=False)

    # TP12 tests
    def test_enc(self):
        print("test visuel")
        g : BoolCircuit
        g,_ = BoolCircuit.encoder()
        g.evaluate()
        # g.display(url=False)

    def test_dec(self):
        print("test visuel")
        g : BoolCircuit
        g = BoolCircuit.decoder()
        g.evaluate()
        # g.display(url=False)
        
    def test_custom_random(self):
        # test visuel
        print("test visuel")
        g : BoolCircuit= BoolCircuit.customrandom()
        # g.display(url=False)
        
    def test_end_dec_id(self):
        print("test visuel")
        encg : BoolCircuit = BoolCircuit.encoder()
        decg : BoolCircuit = BoolCircuit.decoder()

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
        # encg.display(url=False)
        
    def test_hamming_property(self):
        print("test visuel")
        ogencg : BoolCircuit = BoolCircuit.encoder()
        ogdecg : BoolCircuit = BoolCircuit.decoder()
        
        for k in range(1):
            
            encg = BoolCircuit(ogencg.copy())
            decg = BoolCircuit(ogdecg.copy())
            encouts = {encg[n].get_label(): encg[n] for n in encg.get_output_ids()}
            encg.iparallel(decg)
            decinps = {decg[n].get_label(): decg[n] for n in decg.get_input_ids()}


            
            for i in range(7):
                output = encouts["o"+str(i)]
                input = decinps["x"+str(i)]
                pout = output.getlistparentmul()[0]
                cinp = input.bget_children(unckecked=True)
                if i == 6 : 
                    newnot = encg.add_node(node.NOT)
                    encg.add_edge(pout,newnot)
                    encg.add_edge(newnot,cinp)
                else :
                    encg.add_edge(pout,cinp)
                del encg[output.get_id()]
                del encg[input.get_id()]

            # encg.display(url=False)
            encg.evaluate()
            # encg.display(url=False)
            inps = {encg[n].get_label(): encg[n] for n in encg.get_input_ids()}
            r = [node.ONE, node.ZERO, node.ZERO, node.ONE]
            for i in range(4):
                inps[f"x{i}"].set_label(r[i]) 
            # encg.display(url=False)
            encg.evaluate()
            # encg.display(url=False)
            outs = {encg[n].get_label(): encg[n] for n in encg.get_output_ids()}
            for i in range(4):
                self.assertEqual(encg[outs[f"o{i}"].get_unique_parents(uncheked=True)].get_label(), r[i])

    def test_carrylokahead(self):
        print("test visuel")
        g:BoolCircuit = BoolCircuit.carry_lookahead(2)
        # g.display(url=False)
        inps = {g[n].get_label(): g[n] for n in g.get_input_ids()}
        
        inps['c'].set_label(node.ZERO)
        # g.display(url=False)
        g.evaluate()
        # g.display(url=False)

        inps['a0'].set_label(node.ONE)
        inps['a1'].set_label(node.ZERO)
        inps['a2'].set_label(node.ZERO)
        inps['a3'].set_label(node.ONE)
        inps['a4'].set_label(node.ZERO)
        inps['A5'].set_label(node.ZERO)
        inps['A6'].set_label(node.ZERO)
        inps['A7'].set_label(node.ZERO)
        inps['A8'].set_label(node.ZERO)
        inps['A9'].set_label(node.ZERO)


        inps['b0'].set_label(node.ONE)
        inps['b1'].set_label(node.ZERO)
        inps['b2'].set_label(node.ONE)
        inps['b3'].set_label(node.ZERO)
        inps['b4'].set_label(node.ZERO)
        inps['B5'].set_label(node.ZERO)
        inps['B6'].set_label(node.ZERO)
        inps['B7'].set_label(node.ZERO)
        inps['B8'].set_label(node.ZERO)
        inps['B9'].set_label(node.ZERO)

        
        g.evaluate(debug=False)
        # g.display(url=False)
        
    def test_absorbtion(self):
        print("test visuel")
        g = BoolCircuit.empty()
        B = g.add_node("B")
        A = g.add_node("A")
        Acop = g.add_node(node.COPY)
        g.add_edge(A, Acop)
        et = g.add_node(node.AND)
        g.add_edge(Acop, et)
        g.add_edge(B, et)
        ou = g.add_node(node.OR)
        g.add_edge(Acop, ou)
        g.add_edge(et, ou)
        out = g.add_node("output")
        g.add_edge(ou, out)
        g.add_output_id(out)
        # g.display(url=False)
        # print(g)
        g.evaluate()
        # print(g)
        # g.display(url=False)
        # for n in g.get_nodes():
            # print(n.is_copy_delete()) 
            
    def test_morgan(self):
        print("test visuel")
        g = BoolCircuit.empty()
        A = g.add_node("A")
        B = g.add_node("B")
        Anot = g.add_node(node.NOT)
        g.add_edge(A,Anot)
        Bnot = g.add_node(node.NOT)
        g.add_edge(B,Bnot)
        op = g.add_node(node.AND)
        g.add_edge(Anot, op)
        g.add_edge(Bnot, op)
        out = g.add_node("out")
        g.add_edge(op, out)
        g.add_output_id(out)
        # g.display(url=False)
        g.evaluate()
        # g.display(url=False)
        
    def test_allegement(self):
        print("test visuel")
        g = BoolCircuit.empty()
        A = g.add_node("A")
        B = g.add_node("B")
        C = g.add_node("C")
        D = g.add_node("D")
        copy = g.add_node(node.COPY)
        g.add_edge(A,copy)
        Anot = g.add_node(node.NOT)
        g.add_edge(copy, Anot)
        topop = g.add_node(node.OR)
        g.add_edge(B,topop)
        g.add_edge(Anot,topop)
        botpop = g.add_node(node.AND)
        g.add_edge(topop, botpop)
        g.add_edge(copy, botpop)
        out = g.add_node("out")
        g.add_edge(botpop, out)
        g.add_output_id(out)
        
        g.add_edge(C, topop)
        g.add_edge(D, botpop)
        
        # g.display(url=False)
        g.evaluate()
        # g.display(url=False)
        
    
    def test_reduction(self):
        print("test visuel")
        og:BoolCircuit = BoolCircuit.customrandom(40,60,50,50)
        inps = {og[n].get_label(): og[n] for n in og.get_input_ids()}
        entree = {}
        for lab in inps.keys():
            entree[lab] = random.choice([node.ZERO, node.ONE])
        for l, n in inps.items():
            n.set_label(entree[l])
            
        g = BoolCircuit(og.copy())
        g.evaluate()
        inps = {g[n].get_label(): g[n] for n in g.get_input_ids()}
        for l, n in inps.items():
            n.set_label(entree[l])
            
        og.evaluate()
        # og.display(url=False)
        
        g.evaluate()
        # g.display(url=False)
        
    def test_CLA_rec(self):
        print("test visuel")
        g = BoolCircuit.CLA_rec(1)
        g.display(url=False)
        inps = {g[n].get_label(): g[n] for n in g.get_input_ids()}

        inps['c'].set_label(node.ZERO)
        # g.display(url=False)
        inps['a_1'].set_label(node.ONE)
        inps['a_2'].set_label(node.ZERO)
        inps['a_3'].set_label(node.ZERO)
        inps['a_4'].set_label(node.ONE)
        inps['a_5'].set_label(node.ZERO)
        inps['a_6'].set_label(node.ONE)
        inps['a_7'].set_label(node.ONE)
        inps['a_8'].set_label(node.ZERO)

        inps['b_1'].set_label(node.ONE)
        inps['b_2'].set_label(node.ZERO)
        inps['b_3'].set_label(node.ONE)
        inps['b_4'].set_label(node.ZERO)
        inps['b_5'].set_label(node.ZERO)
        inps['b_6'].set_label(node.ZERO)
        inps['b_7'].set_label(node.ONE)
        inps['b_8'].set_label(node.ZERO)
        
        g.evaluate(gifoutput="evaluationCLA8.gif")
        g.display(url=False)
    
        
    def test_ratio(self):
        print("test visuel")
        import statistics
        print()
        ratios = []
        ratiosedge = []
        MAX_I = 1000
        for i in range(MAX_I):
            print("{}/{}".format(i+1, MAX_I), end='\r')
            g:BoolCircuit = BoolCircuit.customrandom(10,15,6,7)
            # g:BoolCircuit = BoolCircuit.random_bool_circ(60, 3, 3)
            
            pre = g.number_of_gate()
            preedge = g.number_of_edge()
            # print(pre)
            # g.display(url=False)
            
            g.evaluate()
            # print(g.get_data())
            post = g.number_of_gate()
            postedge = g.number_of_edge()
            # print(post)
            # g.display(url=False)
            
            ratio = (sum(pre.values())-sum(post.values()))/sum(pre.values())
            ratioedge = (preedge-postedge) /preedge
            ratios.append(ratio)
            ratiosedge.append(ratioedge)
        print()
        mean_ratio = sum(ratios) / len(ratios)
        mean_ratioedge = sum(ratiosedge) / len(ratiosedge)

        std_dev_ratio = statistics.stdev(ratios)
        std_dev_ratioedge = statistics.stdev(ratiosedge)

        print("Moyenne de nombre de porte supprimées : ", mean_ratio)   
        print("Écart type : ", std_dev_ratio)
        
        print("Moyenne d'edges suprimé : ", mean_ratioedge)
        print("Écart type : ", std_dev_ratioedge)
  
    def test_analyse(self):
        print()
        print("test visuel")
        datas = []
        MAX_I = 10
        for i in range(MAX_I):
            print("{}/{}".format(i+1, MAX_I), end='\r')
            g:BoolCircuit = BoolCircuit.customrandom(5,10,15,15)
            # g:BoolCircuit = BoolCircuit.random_bool_circ(60, 3, 3)            
            # g.display(url=False)
            g.evaluate()
            datas.append(g.get_data())
        nbreductions = 0
        means = {}
        for d in datas:
            nbreductions += sum(d.values())
            for k, v in d.items():
                if k not in means:
                    means[k]=v
                else :
                    means[k]+=v
                    
        for k in means.keys():
            means[k] /= nbreductions
            
        print()
        print()
        for k,v in means.items():
            print(k,f": {v:%}")  
        
                    
  

    def test_random(self):
        print("test visuel")
        g = BoolCircuit.customrandom(3,5,5,5)
        # g.display(url=False)
        
        
        
if __name__ == '__main__':  # the following code is called only when
    unittest.main(verbosity=2)
    