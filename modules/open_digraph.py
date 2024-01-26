from typing import List, Dict, Generator
# from type_enforced import Enforcer
# @Enforcer


class node:
    id: int
    label: str
    parents: Dict[int, int]
    children: Dict[int, int]

    def __init__(self, identity: int, label: str, parents: Dict[int, int], children: Dict[int, int]):
        """
        identity: unique id in the graph
        label: string;
        parents: maps a parent nodes id to its multiplicity
        children: maps a child nodes id to its multiplicity 
        """
        self.id = int(identity)
        self.label = str(label)
        self.parents = parents.copy()
        self.children = children.copy()

    def __str__(self):
        return f"Node ID: {self.id}, Label: {self.label}, Parents: {self.parents}, Children: {self.children}"

    def __repr__(self) -> str:
        return repr(str(self))

    def copy(self):
        """
        make a copy of the node
        """
        copyClass = node(self.id, self.label, self.parents, self.children)
        return copyClass
    # Getters
    def get_id(self):
        return self.id
    
    def get_label(self):
        return self.label 
    
    def get_parents(self):
        return self.parents
    
    def get_children(self):
        return self.children
    
    #Setters
    def set_id(self,id_):
        self.id=id_

    def set_label(self,label_):
        self.label = label_

    def set_children(self,children_):
        self.children = children_

    def add_parent_id(self,parent_id):
        if parent_id in self.parents.keys():
            self.parents[parent_id]+=1
        else:
            self.parents[parent_id]=1

    def add_child_id(self,child_id):
        if child_id in self.children.keys():
            self.children[child_id]+=1
        else:
            self.children[child_id]=1

class open_digraph:  # for open directed graph
    inputs: List[int]
    outputs: List[int]
    nodes: Dict[int, node]

    def __init__(self, inputs: List[int], outputs: List[int], nodes: List[node]):
        """inputs: int list; the ids of the input nodes
        outputs: int list; the ids of the output nodes
        nodes: node iter; """
        self.inputs = inputs.copy()
        self.outputs = outputs.copy()
        # self.nodes: <int,node> dict
        self.nodes = {node.id: node.copy() for node in nodes}

    def __str__(self):
        input_str = f"Inputs: {self.inputs}"
        output_str = f"Outputs: {self.outputs}"
        nodes_str = "\n".join([str(node) for node in self.nodes.values()])
        return f"{input_str}\n{output_str}\nNodes:\n{nodes_str}"
    
    def __repr__(self) -> str:
        return repr(str(self))
    
    @classmethod
    def empty(cls):
        """
        Create an empty graph
        """
        cls.inputs = []
        cls.outputs = []
        cls.nodes = {}

    def copy(self):
        copyClass = open_digraph(self.inputs, self.outputs, self.nodes) 
        return copyClass
    
    #Getters
    def get_input_ids(self):
        return self.inputs
    
    def get_output_ids(self):
        return self.outputs
    
    def get_id_node_map(self):
        return self.nodes
    
    def get_nodes(self):
        return self.nodes.values()
        
    def getnode_ids(self):
        return self.nodes.keys()
    
    def get_node_by_id(self,id):
        return self.nodes[id]
    
    def get_nodes_by_ids(self,id_list):
        return [self.nodes[id] for id in id_list]
    
    #Setters
    def set_inputs(self,inpust_):
        self.inputs = inpust_
    
    def set_outputs(self,outputs_):
        self.outputs = outputs_

    def add_input_id(self,input_id):
        self.inputs.append(input_id)

    def add_output_id(self,output_id):
        self.outputs.append(output_id)

    
