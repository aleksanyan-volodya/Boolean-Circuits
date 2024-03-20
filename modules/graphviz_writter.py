try:
    from open_digraph import open_digraph
except:
    from .open_digraph import open_digraph
try:
    from node_class import node
except:
    from .node_class import node
try:
    from boolean_circuit import bool_circ
except:
    from .boolean_circuit import bool_circ
from io import TextIOWrapper
from typing import Callable, Dict


class GraphSaver:
    __graph: open_digraph | bool_circ
    verbose: bool
    target_file = None

    input_color: str
    output_color: str

    __file: TextIOWrapper

    node_format: Dict[str | Callable, Dict[str, str]]
    """
    lambda node : condition or label equality ->
    Graphviz atribute : value
    """

    def __init__(self, graph: open_digraph | bool_circ, filename: str, verbose: bool = True,
                 node_format: Dict[str | Callable, Dict[str, str]] = None,
                 input_color='blue', output_color='red'):
        """
        Saves a graph into a dotfile

         Args:
             graph (open_digraph | bool_circ): The graph to save.
             filename (str): The path of the output file.
             verbose (bool, optional): Indicates whether verbose mode is enabled. Defaults to True.
             node_format (Dict[str | Callable, Dict[str, str]], optional): Format of the graph nodes. Default None.
         """
        self.__graph = graph
        assert filename != None
        self.target_file = filename
        self.verbose = verbose
        self.input_color = input_color
        self.output_color = output_color
        self.node_format = node_format
        self.__save()

    def __save(self):
        """
        saves the graph in .dot format, at the location specified by filename
        @verbose adds both the label and the id
        """
        # srinking the name of the variable
        f = self.target_file
        if not f.endswith(".dot"):
            f = f + ".dot"
        print("Saving in " + f + "...", end="")
        fichier = open(f, "w")
        self.file = fichier
        fichier.write("digraph {\n")

        self.__write_node_declaration()
        self.__write_edges()

        self.file.close()
        self.file = None
        print("\033[92mSuccesfully saved\033[0m")

    def __write_node_declaration(self):
        assert self.__is_file_open()
        inputs, outputs, nodes = self.get_graph().get_info()

        self.file.write("\t// Inputs and outputs declaration :\n")
        # transparent empty nodes for inputs and outputs
        st_str = "\tstart[label=\"\", shape=plaintext];\n"
        end_str = "\tend[label=\"\", shape=plaintext];\n"
        self.file.write(st_str if inputs else "")
        self.file.write(end_str if outputs else "")

        self.file.write("\n\t// Nodes declaration :\n")
        for node_id, xnode in nodes.items():
            attr = self.__get_node_attribute(xnode)
            attr_str = "[" + self.__attr_to_string(attr) + "]"
            self.file.write("\t"+str(node_id)+attr_str+";\n")

    def __get_node_attribute(self, xnode):
        inputs, outputs, nodes = self.get_graph().get_info()
        node_id = xnode.get_id()
        node_attributes = dict()
        # basic attributes
        node_attributes['label'] = xnode.get_label(
        ) + (f"({node_id})" if self.verbose else "")
        node_attributes['color'] = self.input_color if node_id in inputs else self.output_color if node_id in outputs else None

        # custom atributes
        other_attr = self.__get_format_attribute(xnode)
        node_attributes.update(other_attr)
        return node_attributes

    def __write_edges(self):
        assert self.__is_file_open()
        inputs, outputs, nodes = self.get_graph().get_info()

        self.file.write("\n\t// Inputs and outputs\n")
        for inp in inputs:
            self.file.write(f"\tstart -> {inp}[color=blue];\n")
        for out in outputs:
            self.file.write(f"\t{out} -> end[color=red];\n")

        self.file.write("\n\t// Nodes :\n")
        for src_id, src_node in nodes.items():
            # each child appears its multiplicity of times
            child_mul_iter = src_node.get_children().items()
            list_child = [str(ch)
                          for ch, mul in child_mul_iter for _ in range(mul)]
            if len(list_child) == 0:
                continue
            self.file.write(f"\t{src_id} -> " + ", ".join(list_child) + ";\n")
        self.file.write("}\n")

    def get_graph(self):
        return self.__graph

    def __is_file_open(self):
        return not self.file == None

    def __get_format_attribute(self, xnode):
        assert isinstance(xnode, node)
        attrs_res = dict()
        if self.node_format is None:
            return attrs_res

        for c, attrs in self.node_format.items():
            if isinstance(c, Callable):
                if c(xnode):
                    attrs_res.update(attrs)
            elif isinstance(c, str) and c == xnode.get_label():
                attrs_res.update(attrs)
        return attrs_res

    def __attr_to_string(self, attrs):
        fmt = "{}={}"
        l = [fmt.format(attrname, "\""+str(value)+"\"")
             for attrname, value in attrs.items() if value is not None]
        return ", ".join(l)

    # def save_with_format(self):
        #
        #
        # self.__write_node_declaration()
        # self.__write_edges()
        # self.file.close()
        # self.file = None
        # print("\033[92mSuccesfully saved\033[0m")
