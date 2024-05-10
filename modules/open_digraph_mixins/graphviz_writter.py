from __future__ import annotations

from typing import TYPE_CHECKING, Callable, Dict

if TYPE_CHECKING:
    from ..open_digraph import open_digraph
    from ..node_class import node

# node_format: Dict[str | Callable, Dict[str, str]]
"""
lambda node : condition or label equality ->
Graphviz atribute : value
"""


class ToDot:

    def save_as_dot_file(self: open_digraph, filename: str, verbose=False,
                         input_color='blue', output_color='red',
                         node_format: Dict[str | Callable,
                                           Dict[str, str]] = None,
                         log=False):
        """
        saves the graph in .dot format, at the location specified by filename
        @verbose adds both the label and the id
        """
        inputs, outputs, _ = self.get_info()

        def attr_to_string(attrs):
            fmt = "{}={}"
            l = [fmt.format(attrname, str(value))
                 for attrname, value in attrs.items() if value is not None]
            return ", ".join(l)

        def get_node_attribute(xnode: node):

            node_id = xnode.get_id()
            node_attributes = dict()
            # basic attributes
            node_attributes['label'] = xnode.get_formatted_label() 
            node_attributes['color'] = input_color if node_id in inputs else output_color if node_id in outputs else None

            # custom atributes
            other_attr = get_format_attribute(xnode)
            node_attributes.update(other_attr)
            if verbose:
                node_attributes['label'] += f"({node_id})"
            node_attributes['label'] = "\""+node_attributes['label'] +"\""
            return node_attributes

        def get_format_attribute(xnode):
            # assert isinstance(xnode, node)
            attrs_res = dict()
            if node_format is None:
                return attrs_res

            for c, attrs in node_format.items():
                if isinstance(c, Callable):
                    if c(xnode):
                        attrs_res.update(attrs)
                elif isinstance(c, str) and c == xnode.get_label():
                    attrs_res.update(attrs)
            return attrs_res

        if not filename.endswith(".dot"):
            filename = filename + ".dot"
        if log:
            print("Saving in " + filename + "...", end="")
        fichier = open(filename, "w")
        fichier.write("digraph {\n")
        inputs, outputs, nodes = self.get_info()
        fichier.write("\t// Inputs and outputs declaration :\n")
        # transparent nodes for inputs and outputs
        lab = "[label=\"\", shape=plaintext]"
        fichier.write("\tstart"+lab+";\n" if inputs else "")
        fichier.write("\tend"+lab+";\n" if outputs else "")

        fichier.write("\n\t// Nodes declaration :\n")
        for node_id, xnode in nodes.items():
            attr = get_node_attribute(xnode)
            attr_str = "[" + attr_to_string(attr) + "]"
            fichier.write("\t"+str(node_id)+attr_str+";\n")

        fichier.write("\n\t// Inputs and outputs\n")
        for inp in inputs:
            fichier.write(f"\tstart -> {inp}[color=\"{input_color}\"];\n")
        for out in outputs:
            fichier.write(f"\t{out} -> end[color=\"{output_color}\"];\n")
        fichier.write("\n\t// Nodes :\n")
        for src_id, _ in self.get_id_node_map().items():
            # each child appears its multiplicity of times
            list_child = [str(ch) for ch, mul in self[src_id].get_children().items()
                          for _ in range(mul)]
            if len(list_child) == 0:
                continue
            fichier.write(f"\t{src_id} -> " + ", ".join(list_child) + ";\n")
        fichier.write("}\n")
        fichier.close()
        if log:
            print("\033[92mSuccesfully saved\033[0m")
