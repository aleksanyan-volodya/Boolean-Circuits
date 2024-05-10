save_as_dot_file
```py
save_as_dot_file(self: 'open_digraph', filename: 'str', verbose=False, input_color='blue', output_color='red', node_format: 'Dict[str | Callable, Dict[str, str]]' = None, log=False)
```
<pre>
saves the graph in .dot format, at the location specified by filename
@verbose adds both the label and the id
</pre>


[Source code](modules/open_digraph_mixins/graphviz_writter.py#L18)

---
from_dot_file
```py
from_dot_file(dotfilename: 'str') -> 'open_digraph'
```
<pre>
which reads a .dot file and creates an open_digraph from it
</pre>


[Source code](modules/open_digraph_mixins/graphviz_parser.py#L14)

---
iparallel
```py
iparallel(self: 'open_digraph', g: 'open_digraph') -> 'open_digraph'
```
<pre>
Creates a parallel composition of two directed graphs.
The resulting graph contains all the nodes and edges of both input graphs.
:g: The graph to compose in parallel with the current graph.
The composed graph, which is stored in the current instance.
</pre>


[Source code](modules/open_digraph_mixins/operations.py#L10)

---
parallel
```py
parallel(g1: 'open_digraph', g2: 'open_digraph') -> 'open_digraph'
```
<pre>
Creates a parallel composition of two directed graphs.
g1: The first graph to compose in parallel.
g2: The second graph to compose in parallel.
returns the composed graph resulting from the parallel composition of g1 and g2.
</pre>


[Source code](modules/open_digraph_mixins/operations.py#L35)

---
compose
```py
compose(f1: 'open_digraph', f2: 'open_digraph')
```
<pre>
Composes two directed graphs.

f1: The first graph to compose.
f2: The second graph to compose.

returns: The composed graph resulting from the composition of f1 and f2.
</pre>


[Source code](modules/open_digraph_mixins/operations.py#L110)

---
icompose
```py
icompose(self: 'open_digraph', f1: 'open_digraph')
```
<pre>
Composes the current directed graph with another graph.

The resulting graph is stored in the current instance.

:f1: The graph to compose with the current graph.

The composed graph, which is stored in the current instance.

Notes:
    -  The composition is performed by connecting the outputs of the current graph to the inputs
     of the other graph, preserving the connections between the nodes.
    -  The IDs of the nodes in the composed graph are shifted to avoid conflicts between the
     IDs of the two graphs.
</pre>


[Source code](modules/open_digraph_mixins/operations.py#L47)

---
connected_components
```py
connected_components(self) -> 'Tuple[int, Dict]'
```
<pre>
Determines the connected components of the directed graph.

Returnsa a Tuple[int, Dict]: A tuple containing two elements:
     -  The number of connected components in the graph.
     -  A dictionary mapping each node ID to its corresponding component ID.
</pre>


[Source code](modules/open_digraph_mixins/subgraph_extraction.py#L246)

---
extract_sub_graph
```py
extract_sub_graph(self: 'open_digraph', connected)
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph_mixins/subgraph_extraction.py#L11)

---
open_digraphs
```py
open_digraphs(self)
```
<pre>
Decomposes a directed graph into open digraphs with inputs and outputs.

See extract_sub_graph

This function decomposes a directed graph into a list of open digraphs, each containing
inputs and outputs. It first identifies strongly connected components in the graph and then
separates them into distinct open digraphs. Inputs and outputs are added to each open digraph
based on the connections between nodes.

Returns: List[open_digraph] each representing a distinct strongly connected component of the input graph.

Notes:
     -  Each open digraph in the list contains inputs and outputs, making it suitable for further analysis or processing.
     -  Inputs and outputs are added to each open digraph based on the connections between nodes and their respective component IDs.
     -  The resulting list contains open digraphs, which can be used independently or together for further computations.
</pre>


[Source code](modules/open_digraph_mixins/subgraph_extraction.py#L286)

---
strongly_connected_components
```py
strongly_connected_components(self) -> 'Tuple[int, Dict]'
```
<pre>
Returns the number of strongly connected components and a dictionary mapping nodes to their component index.

Returns a Tuple[int, Dict]: A tuple containing two elements:
     -  The number of strongly connected components in the graph.
     -  A dictionary mapping each node to its corresponding component index.

Example :
    Consider a directed graph with nodes A, B, C, and edges (A  -  >  B), (B  -  >  C), (C  -  >  A).
    The function `connected_components()` will return (1, {'A': 0, 'B': 0, 'C': 0}),
    indicating that all nodes are in the same strongly connected component.
</pre>


[Source code](modules/open_digraph_mixins/subgraph_extraction.py#L173)

---
strongly_connected_sub_digraphs
```py
strongly_connected_sub_digraphs(self)
```
<pre>
Decomposes a directed graph into open digraphs with inputs and outputs.

This function decomposes a directed graph into a list of open digraphs, each containing
inputs and outputs. It first identifies strongly connected components in the graph and then
separates them into distinct open digraphs. Inputs and outputs are added to each open digraph
based on the connections between nodes.

Returns: List[open_digraph] each representing a distinct strongly connected component of the input graph.

Notes:
     -  Each open digraph in the list contains inputs and outputs, making it suitable for further analysis or processing.
     -  Inputs and outputs are added to each open digraph based on the connections between nodes and their respective component IDs.
     -  The resulting list contains open digraphs, which can be used independently or together for further computations.
</pre>


[Source code](modules/open_digraph_mixins/subgraph_extraction.py#L224)

---
graph_from_adjacency_matrix
```py
graph_from_adjacency_matrix(matrix)
```
<pre>
Transforms the adhjancy matrix @matrix into a graph (open_digraph) ,
and returns the tranformed graph without inputs nor outputs
</pre>


[Source code](modules/open_digraph_mixins/matrix.py#L14)

---
adjacency_matrix
```py
adjacency_matrix(self: 'open_digraph') -> 'List[List[int]]'
```
<pre>
Generates an adjacency matrix of the graph,
Ignores inputs and outputs

Returns:
matrix (List[List[int]]): Adjacency matrix of the graph
</pre>


[Source code](modules/open_digraph_mixins/matrix.py#L32)

---
check
```py
check(self, what_to_check)
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph_mixins/graph_checker.py#L141)

---
is_well_formed
```py
is_well_formed(self: 'open_digraph')
```
<pre>
Checks if the Graph respects the all the criterias

1) input and output node must be in the graph
2) input node single child and no parent
3) output node single parent and no children
4) each key in nodes corresponds to a node which has the key as id
5) same multiplicity each side of an edge
</pre>


[Source code](modules/open_digraph_mixins/graph_checker.py#L13)

---
Dijkstra
```py
Dijkstra(self: 'open_digraph', src: 'int', tgt: 'int | None' = None, direction: 'int | None' = None) -> 'Tuple[Dict[int, int], Dict[int, int]]'
```
<pre>
Searches shortest distances to other nodes in the graph and the previous node in paths for each node starting
from the src node id if tgt node id is not None, then the algorithms stops as soon as it hits the target node

Parameters:
 < src >  (int): The source node id
[tgt] (int|None): The target node id
    Default is None
[direction] (int|None): The direction on which the algorithme will work
    if direction is set to  - 1, then only looks for parents
    if direction is set to 1, then only looks for children
    if direction is set to None, then looks both ways
    Default is None

Returns:
Tuple[dist, prev]: Tuple composed of dist and prev
if tgt is not specified then
     -  dist (Dict[int, int]): Dictionary containing the shortest distances from the source node to each node
     -  prev (Dict[int, int]): Dictionary containing the previous node in the shortest path for each node
else
     -  dist (Dict[int, int]): Dictionary containing the shortest distances from the source node all seen nodes
     -  prev (Dict[int, int]): Dictionary containing the previous node in the shortest path for each node seen
</pre>


[Source code](modules/open_digraph_mixins/path_length.py#L10)

---
common_ancestors
```py
common_ancestors(self, src: 'int', tgt: 'int') -> 'Dict[int, Tuple[int, int]]'
```
<pre>
Searches all the common ancestors of src and tgt nodes
For every common ancestor node, it searches the distance from src and target

Parameters:
 < src >  (int): The source node id
 < tgt >  (int): The target node id

Returns:
Dict[int, distances]: Dictionary associating to each common ancestor the distances
     -  distances (Tuple[int, int]): Tuple containing the distance from key node to source and from key node to target
</pre>


[Source code](modules/open_digraph_mixins/path_length.py#L96)

---
depth
```py
depth(self: 'open_digraph') -> 'int'
```
<pre>
Returns the depth of the graph.
</pre>


[Source code](modules/open_digraph_mixins/path_length.py#L119)

---
longest_path
```py
longest_path(self: 'open_digraph', u: 'int', v: 'int') -> 'Dict[int:int]'
```
<pre>
Finds the longest path between two nodes.

Note:
    assuming we have a

Args:
    u (int): The starting node of the path.
    v (int): The end node of the path.

Returns:
    Dict[int, int]: A dictionary containing the distances from each node in the path to the starting node
    or int idk
Example :
    if the path is 4 -  > 5 -  > 8 -  > 2 then {4:5,5:8,8:2}
</pre>


[Source code](modules/open_digraph_mixins/path_length.py#L126)

---
shortest_path
```py
shortest_path(self: 'open_digraph', src: 'int', tgt: 'int', direction: 'int | None' = None) -> 'Dict[int, int]'
```
<pre>
Searches the shortest path from src node id to tgt node id

Parameters:
 < src >  (int): The source node id
 < tgt >  (int): The target node id
[direction] (int|None): The direction on which the algorithm will work
    if direction is set to 1, then only looks for parents
    if direction is set to  - 1, then only looks for children
    if direction is set to None, then looks both ways
    Default is None

Returns:
Dict[int, int]: Dictionary associating for each node id in the path its next node id
</pre>


[Source code](modules/open_digraph_mixins/path_length.py#L71)

---
graph_depth
```py
graph_depth(self: 'open_digraph') -> 'int'
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph_mixins/sort.py#L54)

---
maximum_path_and_distance
```py
maximum_path_and_distance(self: 'open_digraph', u_id: 'int', v_id: 'int')
```
<pre>
Returns :
a tuple consisting of firstly the max distance between u and v,
and secondly of the dictionnary representing the longest path between u and v
</pre>


[Source code](modules/open_digraph_mixins/sort.py#L57)

---
node_depth
```py
node_depth(self: 'open_digraph', node_id: 'int') -> 'int'
```
<pre>
Returns the depth of a given node in a graph
</pre>


[Source code](modules/open_digraph_mixins/sort.py#L42)

---
topo_sort
```py
topo_sort(self: 'open_digraph') -> 'List[Set]'
```
<pre>
Topologically sorts the graph nodes.

Note:
    requires a directed acyclic graph (DAG)

Returns:
    None: If sorting is done in place
    open_digraph: The sorted graph

Raises:
    Runtime error if graph is cyclic
</pre>


[Source code](modules/open_digraph_mixins/sort.py#L11)

---
