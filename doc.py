import re
import textwrap
from modules.open_digraph import open_digraph
from modules.boolean_circuit import BoolCircuit
import inspect
import os
current_directory = os.getcwd()

doc_folder = "docs"


operators = ['<', '>', '=', '==', '!=', '<=', '>=', '+', '-', "+=", "-="]


def add_spaces_around_operators(text):
    m = len(max(operators, key=len))
    res = ""
    idx = 0
    while idx < len(text):
        lop = None
        for i in range(1, m+1):
            for op in operators:
                if op == text[idx:idx+i]:
                    lop = len(op)
        res += text[idx] if lop is None else " " + text[idx:idx+lop] + " "
        idx += 1 if lop is None else lop
    return res


def get_all_superclasses(cls):
    all_superclasses = []
    for superclass in cls.__bases__:
        if superclass.__name__ != 'object':
            all_superclasses.append(superclass)
            all_superclasses.extend(get_all_superclasses(superclass))
    return all_superclasses


def generate_docs(cls, docfile=None):
    if docfile is None:
        docfile = doc_folder+"/"+cls.__name__+".md"
    f = open(docfile, "w")
    sub_class = get_all_superclasses(cls)
    for sub in [open_digraph]+sub_class:
        def funcpred(x): return (inspect.isfunction(x) or inspect.ismethod(x))
        def notpriv(x): return hasattr(
            x, '__name__') and not x.__name__.startswith("_")

        def finalpred(x): return notpriv(x) and funcpred(x)
        meth = inspect.getmembers(sub, predicate=finalpred)
        for nom, code_object in meth:
            signature = inspect.signature(code_object)
            documentation = code_object.__doc__
            filename = inspect.getfile(code_object)
            relative_filename = os.path.relpath(filename, current_directory)
            filename = relative_filename

            line_number = inspect.getsourcelines(code_object)[1]
            f.write(str(nom) + "\n")
            f.write("```py\n"+nom+str(signature)+"\n```\n")
            f.write("<pre>\n")
            d = add_spaces_around_operators(textwrap.dedent(
                documentation).strip()) if documentation is not None else "No documentation"
            f.write(d)
            f.write("\n</pre>\n")
            f.write("\n\n[Source code]({}#L{})\n".format(
                filename, line_number))
            f.write("\n---\n")


generate_docs(open_digraph)
generate_docs(BoolCircuit)
