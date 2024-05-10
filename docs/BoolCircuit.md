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
add_edge
```py
add_edge(self, src: int, tgt: int)
```
<pre>
Adds an edge between :src: and :tgt:
@src : parent ID
@tgt : child ID

raises KeyError  -  if one of the two IDs doesnt exist in the graph
</pre>


[Source code](modules/open_digraph.py#L410)

---
add_edges
```py
add_edges(self, edges)
```
<pre>
Adds a list of edge

:edges: list of oais (source  -  >  target)
:raises: KeyError  -  if an ID isn't in the graph
</pre>


[Source code](modules/open_digraph.py#L421)

---
add_input_id
```py
add_input_id(self, input_id: int)
```
<pre>
Set the node @input_id as an input
</pre>


[Source code](modules/open_digraph.py#L348)

---
add_input_node
```py
add_input_node(self, child_id: int) -> None
```
<pre>
Adds a new node which is an input pointing to the node with id :child_id:
</pre>


[Source code](modules/open_digraph.py#L356)

---
add_inputs_outputs
```py
add_inputs_outputs(self, inputs=0, outputs=0)
```
<pre>
Adds inputs and outputs to the directed graph.

This function adds a specified number of input and output nodes to the directed graph.
Inputs and outputs are randomly connected to existing nodes in the graph.

:inputs: number of input nodes to add. Defaults to 0.
:outputs: number of output nodes to add. Defaults to 0.

:raises: AssertionError If inputs or outputs are negative.

Notes:
     -  The function randomly selects existing nodes in the graph to connect to the new inputs and outputs.
     -  Input nodes are labeled as 'i' followed by their ID.
     -  Output nodes are labeled as 'o' followed by their ID.
     -  If there are no existing nodes in the graph, no inputs or outputs are added.
</pre>


[Source code](modules/open_digraph.py#L558)

---
add_node
```py
add_node(self, label='', parents=None, children=None)
```
<pre>
Adds a new node in the graph

label : label of the new node
parents : maps a parent of the new node to its multiplicity
children: maps a child of the new node to its multiplicity
IMPORTANT :
    This method won't add the new node as an input or an output,
    other methods will be used to add inputs/outputs
returns the new node's id

@raise KeyError  -  if an ID isn't in the graph
</pre>


[Source code](modules/open_digraph.py#L377)

---
add_output_id
```py
add_output_id(self, output_id: int)
```
<pre>
Set the node @output_id as an output
</pre>


[Source code](modules/open_digraph.py#L365)

---
add_output_node
```py
add_output_node(self, parent_id: int) -> None
```
<pre>
Adds a new node which is an output pointed by the node with id :parent_id:
</pre>


[Source code](modules/open_digraph.py#L370)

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
assign_unique_integers
```py
assign_unique_integers(self) -> Dict[int, int]
```
<pre>
Assigns unique integers to each node id in the graph,
Ignores inputs and outputs

Returns:
Dict[int, int]: {node id : unique integer i, 0 <= i < n}.
</pre>


[Source code](modules/open_digraph.py#L668)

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
copy
```py
copy(self)
```
<pre>
Returns a copy of the graph
</pre>


[Source code](modules/open_digraph.py#L321)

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
display
```py
display(self, verbose=False, url=True)
```
<pre>
displays the graph directly
by printing a url by default

@verbose adds both the label and the id
@url if false try openning a temp svg
</pre>


[Source code](modules/open_digraph.py#L680)

---
empty
```py
empty()
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph.py#L57)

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
from_dot_file
```py
from_dot_file(dotfilename: 'str') -> 'open_digraph'
```
<pre>
which reads a .dot file and creates an open_digraph from it
</pre>


[Source code](modules/open_digraph_mixins/graphviz_parser.py#L14)

---
get_id_node_map
```py
get_id_node_map(self) -> Dict[int, modules.node_class.node]
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph.py#L250)

---
get_info
```py
get_info(self)
```
<pre>
returns the information of the grap

usage :
inputs, outputs, nodes  =  graph.get_info()
</pre>


[Source code](modules/open_digraph.py#L312)

---
get_input_ids
```py
get_input_ids(self)
```
<pre>
returns a reference to the list
</pre>


[Source code](modules/open_digraph.py#L242)

---
get_interior_node_ids
```py
get_interior_node_ids(self) -> List[int]
```
<pre>
Returns nodes ids that are not input or output
</pre>


[Source code](modules/open_digraph.py#L307)

---
get_node_by_id
```py
get_node_by_id(self, key: int) -> modules.node_class.node
```
<pre>
Returns a reference to the node with the id :key:
:raises: if the id is not found
</pre>


[Source code](modules/open_digraph.py#L258)

---
get_node_by_regex
```py
get_node_by_regex(self, regular_exp: str) -> List[modules.node_class.node]
```
<pre>
Returns a reference to all nodes that satisfy the regex @regularExp
</pre>


[Source code](modules/open_digraph.py#L271)

---
get_node_ids
```py
get_node_ids(self) -> List[int]
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph.py#L255)

---
get_nodes
```py
get_nodes(self) -> List[modules.node_class.node]
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph.py#L252)

---
get_nodes_by_ids
```py
get_nodes_by_ids(self, *id_list)
```
<pre>
Returns references to nodes with the ids :id_list:
:raises: KeyError if an id is not found
</pre>


[Source code](modules/open_digraph.py#L282)

---
get_output_ids
```py
get_output_ids(self)
```
<pre>
returns a reference to the list
</pre>


[Source code](modules/open_digraph.py#L246)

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
identity
```py
identity(n)
```
<pre>
Creates an identity directed graph with n nodes.

This class method creates an identity directed graph with n nodes, where each node has a single input
and a single output. The inputs and outputs are labeled sequentially as 'i0', 'i1', ..., 'in - 1' and
'o0', 'o1', ..., 'on - 1', respectively.

:n: the number of nodes in the identity graph.

returns an identity directed graph with n nodes, each node having a single input and a single output.
</pre>


[Source code](modules/open_digraph.py#L60)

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
is_cyclic
```py
is_cyclic(self)
```
<pre>
tests if the graph is cyclic
</pre>


[Source code](modules/open_digraph.py#L707)

---
is_empty
```py
is_empty(self) -> bool
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph.py#L763)

---
is_identity
```py
is_identity(self) -> bool
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph.py#L769)

---
is_input
```py
is_input(self, nnode: int | modules.node_class.node)
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph.py#L289)

---
is_interior
```py
is_interior(self, nnode: int | modules.node_class.node)
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph.py#L304)

---
is_output
```py
is_output(self, nnode: int | modules.node_class.node)
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph.py#L295)

---
is_terminal
```py
is_terminal(self, nnode: int | modules.node_class.node)
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph.py#L301)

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
max_id
```py
max_id(self)
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph.py#L729)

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
merge_nodes
```py
merge_nodes(self, fs_id: int, snd_id: int)
```
<pre>
TODO TEST and Docs
</pre>


[Source code](modules/open_digraph.py#L799)

---
min_id
```py
min_id(self)
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph.py#L728)

---
new_id
```py
new_id(self)
```
<pre>
Returns an ID that isnt in the graph
</pre>


[Source code](modules/open_digraph.py#L327)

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
normalize_ids
```py
normalize_ids(self)
```
<pre>
passed by reference /!\ side effect
</pre>


[Source code](modules/open_digraph.py#L773)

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
random
```py
random(n: int, bound: int, inputs: int = 0, outputs: int = 0, form: str = 'free', number_generator: Callable[[], float] = <built-in method random of Random object at 0x22636c0>) -> 'open_digraph'
```
<pre>
Generates a random graph based on specified parameters.

Parameters:
 < n >  (int): Number of nodes in the graph
 < bound >  (int): Maximum absolute value for edge weights in the graph

[inputs] (int, optional): Number of inputs, to add to the graph
[outputs] (int, optional): Number of outputs, to add to the graph
[form] (str, optional): Form of the generated graph. Possible forms :
     -  "free": Random graph
     -  "loop - free": Random graph with no self - loops
     -  "DAG": Random (DAG)
     -  "loop - free DAG": Random DAG with no self - loops
     -  "oriented": Random graph with oriented edges
     -  "loop - free oriented": Random graph with oriented edges and no self - loops
     -  "undirected": Random undirected graph
     -  "loop - free undirected": Random undirected graph with no self - loops
[number_generator] (function, optional): random number generator from 0 to 1
      Default is random.random()

Returns:
g (open_digraph): Generated graph object

Errors :
ValueError: If any of the following conditions are violated:
     -  n, bound, inputs, or outputs are positive
     -  form must be valid
</pre>


[Source code](modules/open_digraph.py#L597)

---
remove_edge
```py
remove_edge(self, src: int, tgt: int)
```
<pre>
Removes one edge connecting node at id @src with @tgt
@src : The id of the source node
@tgt : The id of the target node

@raise KeyError  -  if an id isnt in the graph
</pre>


[Source code](modules/open_digraph.py#L462)

---
remove_edges
```py
remove_edges(self, src_tgt_list)
```
<pre>
removes one edge (one multiplicity) of multiple couples of
parents * children
@src_tgt_list : list of ID pairs parent*child to remove a connection

@raise KeyError  -  if an id isnt in the graph
</pre>


[Source code](modules/open_digraph.py#L474)

---
remove_input_id
```py
remove_input_id(self, input_id: int)
```
<pre>
Adds a new input id in the graph
(the node is not removed from the graph)

raises ValueError if not found
</pre>


[Source code](modules/open_digraph.py#L437)

---
remove_node_by_id
```py
remove_node_by_id(self, node_id: int)
```
<pre>
Removes the node at id @node_id with all the edges connected to it
@node_id : The id of the node to be removed

@raise KeyError if not found
</pre>


[Source code](modules/open_digraph.py#L499)

---
remove_nodes_by_ids
```py
remove_nodes_by_ids(self, id_list)
```
<pre>
@raise KeyError if not found
</pre>


[Source code](modules/open_digraph.py#L527)

---
remove_output_id
```py
remove_output_id(self, output_id: int)
```
<pre>
Remove an output id in the graph
(the node is not removed from the graph)
@Raise ValueError if not found
</pre>


[Source code](modules/open_digraph.py#L450)

---
remove_parallel_edges
```py
remove_parallel_edges(self, src: int, tgt: int)
```
<pre>
Removes all the edges connecting node at id @src with @tgt
@src : The id of the source node
@tgt : The id of the target node
</pre>


[Source code](modules/open_digraph.py#L534)

---
remove_several_parallel_edges
```py
remove_several_parallel_edges(self, src_tgt_list)
```
<pre>
Removes all the edges between multiple pairs of src*tgt
@src_tgt_list :  list of ID pairs to remove all the edges from
</pre>


[Source code](modules/open_digraph.py#L545)

---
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
set_inputs
```py
set_inputs(self, inputs)
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph.py#L335)

---
set_nodes
```py
set_nodes(self, nodes: Dict)
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph.py#L343)

---
set_outputs
```py
set_outputs(self, outputs)
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph.py#L339)

---
shift_indices
```py
shift_indices(self, n: int)
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph.py#L731)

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
add_edge
```py
add_edge(self, src: int, tgt: int)
```
<pre>
Adds an edge between :src: and :tgt:
@src : parent ID
@tgt : child ID

raises KeyError  -  if one of the two IDs doesnt exist in the graph
</pre>


[Source code](modules/open_digraph.py#L410)

---
add_edges
```py
add_edges(self, edges)
```
<pre>
Adds a list of edge

:edges: list of oais (source  -  >  target)
:raises: KeyError  -  if an ID isn't in the graph
</pre>


[Source code](modules/open_digraph.py#L421)

---
add_input_id
```py
add_input_id(self, input_id: int)
```
<pre>
Set the node @input_id as an input
</pre>


[Source code](modules/open_digraph.py#L348)

---
add_input_node
```py
add_input_node(self, child_id: int) -> None
```
<pre>
Adds a new node which is an input pointing to the node with id :child_id:
</pre>


[Source code](modules/open_digraph.py#L356)

---
add_inputs_outputs
```py
add_inputs_outputs(self, inputs=0, outputs=0)
```
<pre>
Adds inputs and outputs to the directed graph.

This function adds a specified number of input and output nodes to the directed graph.
Inputs and outputs are randomly connected to existing nodes in the graph.

:inputs: number of input nodes to add. Defaults to 0.
:outputs: number of output nodes to add. Defaults to 0.

:raises: AssertionError If inputs or outputs are negative.

Notes:
     -  The function randomly selects existing nodes in the graph to connect to the new inputs and outputs.
     -  Input nodes are labeled as 'i' followed by their ID.
     -  Output nodes are labeled as 'o' followed by their ID.
     -  If there are no existing nodes in the graph, no inputs or outputs are added.
</pre>


[Source code](modules/open_digraph.py#L558)

---
add_node
```py
add_node(self, label='', parents=None, children=None)
```
<pre>
Adds a new node in the graph

label : label of the new node
parents : maps a parent of the new node to its multiplicity
children: maps a child of the new node to its multiplicity
IMPORTANT :
    This method won't add the new node as an input or an output,
    other methods will be used to add inputs/outputs
returns the new node's id

@raise KeyError  -  if an ID isn't in the graph
</pre>


[Source code](modules/open_digraph.py#L377)

---
add_output_id
```py
add_output_id(self, output_id: int)
```
<pre>
Set the node @output_id as an output
</pre>


[Source code](modules/open_digraph.py#L365)

---
add_output_node
```py
add_output_node(self, parent_id: int) -> None
```
<pre>
Adds a new node which is an output pointed by the node with id :parent_id:
</pre>


[Source code](modules/open_digraph.py#L370)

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
assign_unique_integers
```py
assign_unique_integers(self) -> Dict[int, int]
```
<pre>
Assigns unique integers to each node id in the graph,
Ignores inputs and outputs

Returns:
Dict[int, int]: {node id : unique integer i, 0 <= i < n}.
</pre>


[Source code](modules/open_digraph.py#L668)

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
copy
```py
copy(self)
```
<pre>
Returns a copy of the graph
</pre>


[Source code](modules/open_digraph.py#L321)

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
display
```py
display(self, verbose=False, url=True)
```
<pre>
displays the graph directly
by printing a url by default

@verbose adds both the label and the id
@url if false try openning a temp svg
</pre>


[Source code](modules/open_digraph.py#L680)

---
empty
```py
empty()
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph.py#L57)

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
from_dot_file
```py
from_dot_file(dotfilename: 'str') -> 'open_digraph'
```
<pre>
which reads a .dot file and creates an open_digraph from it
</pre>


[Source code](modules/open_digraph_mixins/graphviz_parser.py#L14)

---
get_id_node_map
```py
get_id_node_map(self) -> Dict[int, modules.node_class.node]
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph.py#L250)

---
get_info
```py
get_info(self)
```
<pre>
returns the information of the grap

usage :
inputs, outputs, nodes  =  graph.get_info()
</pre>


[Source code](modules/open_digraph.py#L312)

---
get_input_ids
```py
get_input_ids(self)
```
<pre>
returns a reference to the list
</pre>


[Source code](modules/open_digraph.py#L242)

---
get_interior_node_ids
```py
get_interior_node_ids(self) -> List[int]
```
<pre>
Returns nodes ids that are not input or output
</pre>


[Source code](modules/open_digraph.py#L307)

---
get_node_by_id
```py
get_node_by_id(self, key: int) -> modules.node_class.node
```
<pre>
Returns a reference to the node with the id :key:
:raises: if the id is not found
</pre>


[Source code](modules/open_digraph.py#L258)

---
get_node_by_regex
```py
get_node_by_regex(self, regular_exp: str) -> List[modules.node_class.node]
```
<pre>
Returns a reference to all nodes that satisfy the regex @regularExp
</pre>


[Source code](modules/open_digraph.py#L271)

---
get_node_ids
```py
get_node_ids(self) -> List[int]
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph.py#L255)

---
get_nodes
```py
get_nodes(self) -> List[modules.node_class.node]
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph.py#L252)

---
get_nodes_by_ids
```py
get_nodes_by_ids(self, *id_list)
```
<pre>
Returns references to nodes with the ids :id_list:
:raises: KeyError if an id is not found
</pre>


[Source code](modules/open_digraph.py#L282)

---
get_output_ids
```py
get_output_ids(self)
```
<pre>
returns a reference to the list
</pre>


[Source code](modules/open_digraph.py#L246)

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
identity
```py
identity(n)
```
<pre>
Creates an identity directed graph with n nodes.

This class method creates an identity directed graph with n nodes, where each node has a single input
and a single output. The inputs and outputs are labeled sequentially as 'i0', 'i1', ..., 'in - 1' and
'o0', 'o1', ..., 'on - 1', respectively.

:n: the number of nodes in the identity graph.

returns an identity directed graph with n nodes, each node having a single input and a single output.
</pre>


[Source code](modules/open_digraph.py#L60)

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
is_cyclic
```py
is_cyclic(self)
```
<pre>
tests if the graph is cyclic
</pre>


[Source code](modules/open_digraph.py#L707)

---
is_empty
```py
is_empty(self) -> bool
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph.py#L763)

---
is_identity
```py
is_identity(self) -> bool
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph.py#L769)

---
is_input
```py
is_input(self, nnode: int | modules.node_class.node)
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph.py#L289)

---
is_interior
```py
is_interior(self, nnode: int | modules.node_class.node)
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph.py#L304)

---
is_output
```py
is_output(self, nnode: int | modules.node_class.node)
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph.py#L295)

---
is_terminal
```py
is_terminal(self, nnode: int | modules.node_class.node)
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph.py#L301)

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
max_id
```py
max_id(self)
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph.py#L729)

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
merge_nodes
```py
merge_nodes(self, fs_id: int, snd_id: int)
```
<pre>
TODO TEST and Docs
</pre>


[Source code](modules/open_digraph.py#L799)

---
min_id
```py
min_id(self)
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph.py#L728)

---
new_id
```py
new_id(self)
```
<pre>
Returns an ID that isnt in the graph
</pre>


[Source code](modules/open_digraph.py#L327)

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
normalize_ids
```py
normalize_ids(self)
```
<pre>
passed by reference /!\ side effect
</pre>


[Source code](modules/open_digraph.py#L773)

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
random
```py
random(n: int, bound: int, inputs: int = 0, outputs: int = 0, form: str = 'free', number_generator: Callable[[], float] = <built-in method random of Random object at 0x22636c0>) -> 'open_digraph'
```
<pre>
Generates a random graph based on specified parameters.

Parameters:
 < n >  (int): Number of nodes in the graph
 < bound >  (int): Maximum absolute value for edge weights in the graph

[inputs] (int, optional): Number of inputs, to add to the graph
[outputs] (int, optional): Number of outputs, to add to the graph
[form] (str, optional): Form of the generated graph. Possible forms :
     -  "free": Random graph
     -  "loop - free": Random graph with no self - loops
     -  "DAG": Random (DAG)
     -  "loop - free DAG": Random DAG with no self - loops
     -  "oriented": Random graph with oriented edges
     -  "loop - free oriented": Random graph with oriented edges and no self - loops
     -  "undirected": Random undirected graph
     -  "loop - free undirected": Random undirected graph with no self - loops
[number_generator] (function, optional): random number generator from 0 to 1
      Default is random.random()

Returns:
g (open_digraph): Generated graph object

Errors :
ValueError: If any of the following conditions are violated:
     -  n, bound, inputs, or outputs are positive
     -  form must be valid
</pre>


[Source code](modules/open_digraph.py#L597)

---
remove_edge
```py
remove_edge(self, src: int, tgt: int)
```
<pre>
Removes one edge connecting node at id @src with @tgt
@src : The id of the source node
@tgt : The id of the target node

@raise KeyError  -  if an id isnt in the graph
</pre>


[Source code](modules/open_digraph.py#L462)

---
remove_edges
```py
remove_edges(self, src_tgt_list)
```
<pre>
removes one edge (one multiplicity) of multiple couples of
parents * children
@src_tgt_list : list of ID pairs parent*child to remove a connection

@raise KeyError  -  if an id isnt in the graph
</pre>


[Source code](modules/open_digraph.py#L474)

---
remove_input_id
```py
remove_input_id(self, input_id: int)
```
<pre>
Adds a new input id in the graph
(the node is not removed from the graph)

raises ValueError if not found
</pre>


[Source code](modules/open_digraph.py#L437)

---
remove_node_by_id
```py
remove_node_by_id(self, node_id: int)
```
<pre>
Removes the node at id @node_id with all the edges connected to it
@node_id : The id of the node to be removed

@raise KeyError if not found
</pre>


[Source code](modules/open_digraph.py#L499)

---
remove_nodes_by_ids
```py
remove_nodes_by_ids(self, id_list)
```
<pre>
@raise KeyError if not found
</pre>


[Source code](modules/open_digraph.py#L527)

---
remove_output_id
```py
remove_output_id(self, output_id: int)
```
<pre>
Remove an output id in the graph
(the node is not removed from the graph)
@Raise ValueError if not found
</pre>


[Source code](modules/open_digraph.py#L450)

---
remove_parallel_edges
```py
remove_parallel_edges(self, src: int, tgt: int)
```
<pre>
Removes all the edges connecting node at id @src with @tgt
@src : The id of the source node
@tgt : The id of the target node
</pre>


[Source code](modules/open_digraph.py#L534)

---
remove_several_parallel_edges
```py
remove_several_parallel_edges(self, src_tgt_list)
```
<pre>
Removes all the edges between multiple pairs of src*tgt
@src_tgt_list :  list of ID pairs to remove all the edges from
</pre>


[Source code](modules/open_digraph.py#L545)

---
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
set_inputs
```py
set_inputs(self, inputs)
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph.py#L335)

---
set_nodes
```py
set_nodes(self, nodes: Dict)
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph.py#L343)

---
set_outputs
```py
set_outputs(self, outputs)
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph.py#L339)

---
shift_indices
```py
shift_indices(self, n: int)
```
<pre>
No documentation
</pre>


[Source code](modules/open_digraph.py#L731)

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
parse
```py
parse(*graphs_strs: 'str') -> 'BoolCircuit'
```
<pre>
No documentation
</pre>


[Source code](modules/boolean_circuit_mixins/parsing.py#L11)

---
absorbtion
```py
absorbtion(self: 'BoolCircuit', nodeA: 'node', topoperation: 'node', bottomoperation: 'node')
```
<pre>
perform Absorbtion theorem

A.(A + B)  =  A
 ^ bottom operation
A + (A.B)  =  A
    ^ top operation
</pre>


[Source code](modules/boolean_circuit_mixins/evaluate.py#L530)

---
addData
```py
addData(name)
```
<pre>
No documentation
</pre>


[Source code](modules/boolean_circuit_mixins/evaluate.py#L88)

---
allegement
```py
allegement(self: 'BoolCircuit', nodeA: 'node', notnode: 'node')
```
<pre>
Perform allegement theorem
A.(!A + B) = A.B
A + (!A.B) = A + B
</pre>


[Source code](modules/boolean_circuit_mixins/evaluate.py#L578)

---
and_eval
```py
and_eval(self: 'BoolCircuit', bit: 'node', andnode: 'node')
```
<pre>
evaluate an and
</pre>


[Source code](modules/boolean_circuit_mixins/evaluate.py#L145)

---
andnode_pattern_matcher
```py
andnode_pattern_matcher(self: 'BoolCircuit', andnode: 'node')
```
<pre>
reconize the pattern and apply transform
return true if a pattern have been reconized and performed
</pre>


[Source code](modules/boolean_circuit_mixins/evaluate.py#L285)

---
as_identity
```py
as_identity(self: 'BoolCircuit', idnode: 'node')
```
<pre>
transform a node into identity
</pre>


[Source code](modules/boolean_circuit_mixins/evaluate.py#L509)

---
bad_cdition
```py
bad_cdition(self: 'BoolCircuit', bit: 'node', cnode: 'node', cdt)
```
<pre>
Block the rest if bad condition
for rules AND and OR from TP11
</pre>


[Source code](modules/boolean_circuit_mixins/evaluate.py#L125)

---
bit_pattern_matcher
```py
bit_pattern_matcher(self: 'BoolCircuit', bitnode: 'node')
```
<pre>
reconize a pattern and apply transform
return true if a pattern have been reconized and performed
</pre>


[Source code](modules/boolean_circuit_mixins/evaluate.py#L187)

---
copy_associativity
```py
copy_associativity(self: 'BoolCircuit', parentCopy: 'node', childCopy: 'node')
```
<pre>
perform copy association
</pre>


[Source code](modules/boolean_circuit_mixins/evaluate.py#L429)

---
copy_eval
```py
copy_eval(self: 'BoolCircuit', bit: 'node', copynode: 'node')
```
<pre>
Evaluation d'un copy
</pre>


[Source code](modules/boolean_circuit_mixins/evaluate.py#L97)

---
copynode_pattern_matcher
```py
copynode_pattern_matcher(self: 'BoolCircuit', copynode: 'node')
```
<pre>
reconize the pattern and apply transform
return true if a pattern have been reconized and performed
</pre>


[Source code](modules/boolean_circuit_mixins/evaluate.py#L222)

---
deMorgan
```py
deMorgan(self: 'BoolCircuit', midnode: 'node')
```
<pre>
preform De Morgan Theorems

!A.!B  =  !(A + B)
!A + !B  =  !(A.B)
</pre>


[Source code](modules/boolean_circuit_mixins/evaluate.py#L553)

---
deletation
```py
deletation(self: 'BoolCircuit', opnode: 'node', copynode: 'node')
```
<pre>
perform a delete copy node
</pre>


[Source code](modules/boolean_circuit_mixins/evaluate.py#L450)

---
evaluate
```py
evaluate(self: 'BoolCircuit', gifoutput=None, debug=False)
```
<pre>
Permet de reduire et evaluer un circuit

Paramètres :
    gifoutput : str, optionnel
        Chemin de sortie pour le fichier GIF généré. Par défaut, None.
    debug : bool, optionnel
        Si True, active le mode debug pour l'évaluation. Par défaut, False.
</pre>


[Source code](modules/boolean_circuit_mixins/evaluate.py#L22)

---
get_data
```py
get_data(self)
```
<pre>
No documentation
</pre>


[Source code](modules/boolean_circuit_mixins/evaluate.py#L94)

---
gifity
```py
gifity(self)
```
<pre>
generate the gif of the evaluation
</pre>


[Source code](modules/boolean_circuit_mixins/evaluate.py#L622)

---
neutral_eval
```py
neutral_eval(self: 'BoolCircuit', netral: 'node') -> 'bool'
```
<pre>
Evaluate a neutral element
</pre>


[Source code](modules/boolean_circuit_mixins/evaluate.py#L171)

---
not_eval
```py
not_eval(self: 'BoolCircuit', bit: 'node', notnode: 'node')
```
<pre>
Evaluation d'un not
</pre>


[Source code](modules/boolean_circuit_mixins/evaluate.py#L110)

---
not_involution
```py
not_involution(self: 'BoolCircuit', topnot: 'node', bottomnot: 'node')
```
<pre>
perform a not involution
</pre>


[Source code](modules/boolean_circuit_mixins/evaluate.py#L498)

---
not_trough_copy
```py
not_trough_copy(self: 'BoolCircuit', notnode: 'node', copynode: 'node')
```
<pre>
move not throught a copy node
</pre>


[Source code](modules/boolean_circuit_mixins/evaluate.py#L482)

---
not_trough_xor
```py
not_trough_xor(self: 'BoolCircuit', notnode: 'node', xornode: 'node')
```
<pre>
pass a not trough a xor
</pre>


[Source code](modules/boolean_circuit_mixins/evaluate.py#L468)

---
notnode_pattern_matcher
```py
notnode_pattern_matcher(self: 'BoolCircuit', notnode: 'node')
```
<pre>
reconize the pattern and apply transform
return true if a pattern have been reconized and performed
</pre>


[Source code](modules/boolean_circuit_mixins/evaluate.py#L256)

---
or_eval
```py
or_eval(self: 'BoolCircuit', bit: 'node', ornode: 'node')
```
<pre>
evaluate an OR
</pre>


[Source code](modules/boolean_circuit_mixins/evaluate.py#L150)

---
ornode_pattern_matcher
```py
ornode_pattern_matcher(self: 'BoolCircuit', ornode: 'node')
```
<pre>
reconize the pattern and apply transform
return true if a pattern have been reconized and performed
</pre>


[Source code](modules/boolean_circuit_mixins/evaluate.py#L335)

---
resetData
```py
resetData()
```
<pre>
No documentation
</pre>


[Source code](modules/boolean_circuit_mixins/evaluate.py#L85)

---
simple_association
```py
simple_association(self: 'BoolCircuit', parent: 'node', child: 'node')
```
<pre>
perfom simple associativity of operator
</pre>


[Source code](modules/boolean_circuit_mixins/evaluate.py#L521)

---
xor_associativity
```py
xor_associativity(self: 'BoolCircuit', parentXor: 'node', childXor: 'node')
```
<pre>
perform xor association
</pre>


[Source code](modules/boolean_circuit_mixins/evaluate.py#L419)

---
xor_eval
```py
xor_eval(self: 'BoolCircuit', bit: 'node', xornode: 'node')
```
<pre>
Evaluate a XOR
</pre>


[Source code](modules/boolean_circuit_mixins/evaluate.py#L155)

---
xor_involution
```py
xor_involution(self: 'BoolCircuit', copynode: 'node', xornode: 'node')
```
<pre>
perform xor involution
</pre>


[Source code](modules/boolean_circuit_mixins/evaluate.py#L439)

---
xornode_pattern_matcher
```py
xornode_pattern_matcher(self: 'BoolCircuit', xornode: 'node')
```
<pre>
reconize the pattern and apply transform
return true if a pattern have been reconized and performed
</pre>


[Source code](modules/boolean_circuit_mixins/evaluate.py#L383)

---
customrandom
```py
customrandom(MIN_PER_RANK=3, MAX_PER_RANK=5, MIN_RANKS=8, MAX_RANKS=8) -> 'BoolCircuit'
```
<pre>
Génère un circuit booléen aléatoire avec une distribution contrôlée de noeuds et de rangs.

Parameters:
    MIN_PER_RANK (int): Le nombre minimum de noeuds par rang. Par défaut, 3.
    MAX_PER_RANK (int): Le nombre maximum de noeuds par rang. Par défaut, 5.
    MIN_RANKS (int): Le nombre minimum de rangs. Par défaut, 8.
    MAX_RANKS (int): Le nombre maximum de rangs. Par défaut, 8.

Returns:
    BoolCircuit: Un circuit booléen généré aléatoirement.
</pre>


[Source code](modules/boolean_circuit_mixins/modified_random.py#L12)

---
CLA_rec
```py
CLA_rec(n: 'int')
```
<pre>
No documentation
</pre>


[Source code](modules/boolean_circuit_mixins/factory.py#L386)

---
adder
```py
adder(n) -> 'BoolCircuit'
```
<pre>
No documentation
</pre>


[Source code](modules/boolean_circuit_mixins/factory.py#L117)

---
carry_lookahead
```py
carry_lookahead(n: 'int') -> 'BoolCircuit'
```
<pre>
TODO Documentation
TODO Optimisation de n  =  1
Args:
    n:

Returns:
NOT WORKING
</pre>


[Source code](modules/boolean_circuit_mixins/factory.py#L202)

---
decoder
```py
decoder() -> 'BoolCircuit'
```
<pre>
Creates a Hamming decoder for 2^n - n - 1 bits message using 2^n - 1 bits (n = 3 : 4 -  > 7)
</pre>


[Source code](modules/boolean_circuit_mixins/factory.py#L304)

---
encoder
```py
encoder() -> 'BoolCircuit'
```
<pre>
Creates a Hamming encoder for 2^n - n - 1 bits message using 2^n - 1 bits (n = 3 : 7 -  > 4)
</pre>


[Source code](modules/boolean_circuit_mixins/factory.py#L287)

---
from_int
```py
from_int(k: 'int', n: 'int' = 8) -> 'BoolCircuit'
```
<pre>
k : l'entier a convertir
n : sur combien de bit
</pre>


[Source code](modules/boolean_circuit_mixins/factory.py#L102)

---
half_adder
```py
half_adder(n: 'int') -> 'BoolCircuit'
```
<pre>
No documentation
</pre>


[Source code](modules/boolean_circuit_mixins/factory.py#L192)

---
random_bool_circ
```py
random_bool_circ(n: 'int', nb_inputs: 'int', nb_outputs: 'int') -> 'BoolCircuit'
```
<pre>
Generate a random boolean circuit

Args:
    n (int): Number of nodes in the circuit
    nb_inputs (int): Number of input nodes in the circuit
    nb_outputs (int): Number of output nodes in the circuit

Returns:
    bool_circ: Boolean circuit object representing the generated random circuit
</pre>


[Source code](modules/boolean_circuit_mixins/factory.py#L14)

---
