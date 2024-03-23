from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .open_digraph import open_digraph


class ToDot:
    def save_as_dot_file(self: open_digraph, filename: str, verbose=False) -> None:
        """
        saves the graph in .dot format, at the location specified by filename
        @verbose adds both the label and the id
        """
        if not filename.endswith(".dot"):
            filename = filename + ".dot"
        print("Saving in " + filename + "...", end="")
        fichier = open(filename, "w")
        fichier.write("digraph {\n")
        inputs, outputs, _ = self.get_info()
        fichier.write("\t// Inputs and outputs declaration :\n")
        # transparent nodes for inputs and outputs
        st_str = "\tstart[label=\"\", shape=plaintext];\n"
        end_str = "\tend[label=\"\", shape=plaintext];\n"
        fichier.write(st_str if inputs else "")
        fichier.write(end_str if outputs else "")
        fichier.write("\n\t// Nodes declaration :\n")
        for n in self.get_nodes():
            name = "{}".format(n.get_id())
            sup = f"({name})" if verbose else ""
            lab = "[label=\"{}\"]".format(n.get_label() + sup)
            fichier.write("\t" + name + lab + ";\n")

        fichier.write("\n\t// Inputs and outputs\n")
        for inp in inputs:
            fichier.write(f"\tstart -> {inp};\n")
        for out in outputs:
            fichier.write(f"\t{out} -> end;\n")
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
        print("\033[92mSuccesfully saved\033[0m")
