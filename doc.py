import inspect

from modules.open_digraph import open_digraph
f = open("Doc.md", "w")

methodes = dir(open_digraph)
for nom_methode in methodes:
    methode = getattr(open_digraph, nom_methode)
    if callable(methode) and not nom_methode.startswith("_"):
        signature = inspect.signature(methode)
        f.write("```py\n"+nom_methode+str(signature)+"\n```\n")
        desc = methode.__doc__
        f.write("\n```\n")
        f.write(desc.replace("```", "").replace(
            ":", "") if desc is not None else "\n")
        f.write("\n```\n")

        f.write("---\n")
        # print(nom_methode)
        # print(methode.__doc__)
