Members :
    Arthur SAILLANT, 
    Clement COURNIL-RABEUX,
    Volodya ALEKSANYAN


## Session 3 :

### Exercise 1 :

random_int_list()

```py
def random_int_list(n: int, bound: int, number_generator: Callable[[], float] = random.random) -> List[int]:
    """
    Generates a list of random integers

    Parameters:
    <n> (int): The number of elements to generate
    <bound> (int): The upper bound (inclusive)
    
    [number_generator] (Callable[[], float], optional): The random number generator function
        Default is random.random

    Returns:
    List[int]: A list of @n random integers from 0 to @bound (inclusive)
    """
    return [random_integer(0, bound, number_generator) for _ in range(n)]
```
[source code](./modules/matrix.py#L7)


### Exercise 2 and 3 :

random_int_matrix()
```py
def random_int_matrix(n: int, bound: int, null_diag : bool = True, number_generator = random.random) -> List[List[int]]:
    """ 
    Genrates a random matrix of size @n with values between 0 and @bound (inclusive),
    optionally allowing a null diagonal

    Parameters:
    <n> (int): The number of elements to generate
    <bound> (int): The upper bound (inclusive)

    [null_diag] (bool, optional): If True, diagonal elements are set to zero. 
        Default is True
    [number_generator] (Callable[[], float], optional): The random number generator function
        Default is random.random

    Returns:
    List[List[int]]: random generated matrix
    """
    matrix: List[List[int]] = [random_int_list(n, bound, number_generator) for _ in range(n)]

    if null_diag:
        random_int_diagonal(n, 0, matrix, number_generator)

    return matrix
```
<!-- [source code](./modules/matrix.py#random_int_matrix) -->
[source code](./modules/matrix.py#L40)


### Exercise 4 :

random_symetric_int_matrix
```py
def random_symetric_int_matrix(n: int, bound: int, null_diag: bool = True, number_generator = random.random) -> List[List[int]]:
    """
    Generates a random symetric matrix of size @n with values bettween 0 and @bound (inclusive),
    optionally allowing a null diagonal

    Parameters:
    <n> (int): The number of elements to generate
    <bound> (int): The upper bound (inclusive)

    [null_diag] (bool, optional): If True, diagonal elements are set to zero. 
        Default is True
    [number_generator] (Callable[[], float], optional): The random number generator function
        Default is random.random
        
    Returns:
    List[List[int]]: random generated matrix
    """
    matrix: List[List[int]] = [[0]*n for i in range(n)]

    # Not diagonal elements
    for i in range(n-1):
        for j in range(i+1, n):
            matrix[i][j] = random_integer(0, bound, number_generator)
            matrix[j][i] = matrix[i][j]

    # Diagonal elements
    if not null_diag:
        random_int_diagonal(n, bound, matrix, number_generator)

    return matrix
```
<!-- [source code](./modules/matrix.py#random_symetric_int_matrix) -->
[source code](./modules/matrix.py#L64)


### Exercise 5 :

random_oriented_int_matrix
```py
def random_oriented_int_matrix(n: int, bound: int, null_diag: bool = True, number_generator: Callable[[], float] = random.random) -> List[List[int]]:
    """
    Generates a random oriented integer matrix of size @n with values bettween 0 and @bound (inclusive),
    optionally allowing a null diagonal

    Parameters:
    <n> (int): The number of elements to generate
    <bound> (int): The upper bound (inclusive)

    [null_diag] (bool, optional): If True, diagonal elements are set to zero. 
        Default is True
    [number_generator] (Callable[[], float], optional): The random number generator function
        Default is random.random
        
    Returns:
    List[List[int]]: random generated matrix
    """
    matrix: List[List[int]] = [[0]*n for i in range(n)]

    # Not diagonal elements
    for i in range(n-1):
        for j in range(i+1, n):

            # randomly picks wheter [i][j] will be set to 0 or [j][i]
            if random.random() <= 0.5:
                i, j = j, i

            matrix[i][j] = random_integer(0, bound, number_generator)

            # If 0 then try to set random number to the other edge
            if not matrix[i][j]: 
                matrix[j][i] = random_integer(0, bound, number_generator)

    # Diagonal elements
    if not null_diag:
        random_int_diagonal(n, bound, matrix, number_generator)

    return matrix
```
<!-- [source code](./modules/matrix.py#random_oriented_int_matrix) -->
[source code](./modules/matrix.py#L95)

### Exercise 6 :

The matrix of a dag is triangular
random_dag_int_matrix

```py
def random_dag_int_matrix(n: int, bound: int, null_diag: bool = True, number_generator: Callable[[], float] = random.random, connected: bool = False) -> List[List[int]]:
    """
    Generates a random DAG integer matrix of size @n with values bettween 0 and @bound (inclusive),
    optionally allowing a null diagonal, with the option to make it connected
    If connected is True, the matrix represents a DAG with all nodes connected,
    otherwise, a normal triangular matrix is generated

    Parameters:
    <n> (int): The number of elements to generate
    <bound> (int): The upper bound (inclusive)

    [null_diag] (bool, optional): If True, diagonal elements are set to zero
        Default is True
    [number_generator] (Callable[[], float], optional): The random number generator function
        Default is random.random
    [connected] (bool, optional): If True, generates a connected DAG using DFS
        Default is False

    Returns:
    List[List[int]]: random generated matrix
    """
    matrix: List[List[int]] = [[0]*n for i in range(n)]

    def dfs(node):
        """
        DFS to connect nodes in a random order
        """
        visited[node] = True

        # Consider only not visited nodes
        neighbors: List[int] = [i for i in range(node, n) if not visited[i]]

        random.shuffle(neighbors)

        # At least 1 neighbor
        for neighbor in neighbors[:random_integer(1, n-node, number_generator)]:
            matrix[node][neighbor] = random_integer(1, bound, number_generator)
            dfs(neighbor)

    # Connect all nodes using DFS
    if connected:
        #Visited nodes
        visited: List[bool] = [False]*n     

        for node in range(n):
            if not visited[node]:
                dfs(node)
    
    # Generate a normal triangular matrix
    else:
        for i in range(n-1):
            for j in range(i+1, n):
                matrix[i][j] = random_integer(0, bound, number_generator)

    # Diagonal elements
    if not null_diag:
        random_int_diagonal(n, bound, matrix, number_generator)

    return matrix
```

[source code](./modules/matrix.py#L134)

### Exercise 7 :

graph_from_adjacency_matrix
```py
    @classmethod
    def graph_from_adjacency_matrix(cls, matrix):
        """
        Transforms the adhjancy matrix @matrix into a graph (open_digraph) ,
        and returns the tranformed graph without inputs nor outputs
        """
        n = len(matrix)
        g = cls.empty()
        for i in range(n):
            g.add_node(label="n{}".format(i))
        for i in range(n):
            for j in range(n):
                for _ in range(matrix[i][j]):
                    g.add_edge(i, j)
        return g
```
[source code](./modules//open_digraph.py#L1122)

[Test source code](./tests/open_digraph_test.py#L249)

### Exercise 8 :

random
```py
class open_digraph:
    ...
    @classmethod
    def random(cls, n: int, bound: int, inputs: int = 0, outputs: int = 0,
               form: str = "free", number_generator: Callable[[], float] = random.random) -> object:
        """
        Generates a random graph based on specified parameters.

        Parameters:
        <n> (int): Number of nodes in the graph
        <bound> (int): Maximum absolute value for edge weights in the graph

        [inputs] (int, optional): Number of inputs, to add to the graph
        [outputs] (int, optional): Number of outputs, to add to the graph
        [form] (str, optional): Form of the generated graph. Possible forms :
            - "free": Random graph
            - "loop-free": Random graph with no self-loops
            - "DAG": Random (DAG)
            - "loop-free DAG": Random DAG with no self-loops
            - "oriented": Random graph with oriented edges
            - "loop-free oriented": Random graph with oriented edges and no self-loops
            - "undirected": Random undirected graph
            - "loop-free undirected": Random undirected graph with no self-loops
        [number_generator] (function, optional): random number generator from 0 to 1
              Default is random.random()

        Returns:
        g (open_digraph): Generated graph object

        Errors :
        ValueError: If any of the following conditions are violated:
            - n, bound, inputs, or outputs are positive
            - form must be valid
        """
        if n < 0:
            raise ValueError("Number of nodes <n> cannot be negative")
        if bound < 0:
            raise ValueError("Bound value cannot be negative")
        if inputs < 0:
            raise ValueError("Number of inputs cannot be negative")
        if outputs < 0:
            raise ValueError("Number of outputs cannot be negative")

        form = form.strip().lower()
        # shorter the name
        gen = number_generator
        b = bound
        rand_matrix = lambda **k: random_matrix(n,
                                                b, number_generator=gen, **k)
        if form == "free":
            matrix = random_matrix(n, b, number_generator=gen)
        elif form == "loop-free":
            matrix = rand_matrix(null_diag=True)
        elif form == "dag":
            matrix = rand_matrix(dag=True)
        elif "loop-free" in form and "dag" in form:
            matrix = rand_matrix(null_diag=True, dag=True)
        elif form == "oriented":
            matrix = rand_matrix(oriented=True)
        elif "loop-free" in form and "oriented" in form:
            matrix = rand_matrix(null_diag=True, oriented=True)
        elif form == "undirected":
            matrix = rand_matrix(undirected=True)
        elif "loop-free" in form and "undirected" in form:
            matrix = rand_matrix(null_diag=True, undirected=True)
        else:
            raise ValueError("Invalid form. Please choose a valid form.")

        g = open_digraph.graph_from_adjacency_matrix(matrix)
        # Adding inputs ids
        g.add_inputs_outputs(inputs=inputs, outputs=outputs)
        return g
```
[source code](./modules/open_digraph.py#L841)

[Test source code](./tests/open_digraph_test.py#L213)

### Exercise 9 :

assign_unique_integers

```py
class open_digraph:
    ...
    def assign_unique_integers(self) -> Dict[int, int]:
        """
        Assigns unique integers to each node id in the graph,
        Ignores inputs and outputs

        Returns:
        Dict[int, int]: {node id : unique integer i, 0<=i<n}.
        """
        return {node_id: i for i, node_id in enumerate(self.get_node_ids_nor_input_nor_output())}
```
[source code](./modules/open_digraph.py#L934)

### Exercise 10 :

adjacency_matrix

```py
class open_digraph:
    ...
    def adjacency_matrix(self) -> List[List[int]]:
        """
        Generates an adjacency matrix of the graph,
        Ignores inputs and outputs

        Returns:
        matrix (List[List[int]]): Adjacency matrix of the graph

        """
        # Get nodes ids whitout inputs and outputs, assigned to unique integer
        node_index_map: Dict[int, int] = self.assign_unique_integers()

        # Initialize the adjacency matrix with zeros
        n: int = len(node_index_map)
        matrix: List[List[int]] = [[0] * n for _ in range(n)]

        # Iterate over each node and its children
        for node_id, node_index in node_index_map.items():
            children: Dict[int, int] = self.get_node_by_id(
                node_id).get_children()

            for child_id in children:
                if child_id in node_index_map:  # Ignore connections to input and output nodes
                    child_index: int = node_index_map[child_id]
                    matrix[node_index][child_index] = children[child_id]

        return matrix
```
[source code](./modules/open_digraph.py#L944)

[Test source code](./tests/open_digraph_test.py#L249)

### Exercise 11 (Bonus) :

random_int_matrix
see execise 1
[source code](./modules/matrix.py#L40)



## Session 6 :

### Exercise 1 :

iparallel and parallel 

```py
class open_digraph:
    ...
    def iparallel(self, g):
        """
        Creates a parallel composition of two directed graphs.
        The resulting graph contains all the nodes and edges of both input graphs.

        :g: The graph to compose in parallel with the current graph.

        The composed graph, which is stored in the current instance.
        """
        if g == open_digraph.empty():
            return self

        M1: int = self.max_id()
        M2: int = g.max_id()

        if M1 > M2:
            Max: int = M1
            Min: int = g.min_id()
        else:
            Max: int = M2
            Min: int = self.min_id()

        # Shift all ids of self so there is no conflict
        self.shift_indices(Max-Min+1)

        # self will not share the nodes of g
        self.get_id_node_map().update(g.get_id_node_map().copy())
        self.get_input_ids().extend(g.get_input_ids().copy())
        self.get_output_ids().extend(g.get_output_ids().copy())

        return self

    @classmethod
    def parallel(cls, g1, g2) -> object:
        """
        Creates a parallel composition of two directed graphs.
        g1: The first graph to compose in parallel.
        g2: The second graph to compose in parallel.

        returns the composed graph resulting from the parallel composition of g1 and g2.
        """
        return g1.copy().iparallel(g2)
```
[iparallel source code](./modules/open_digraph.py#L1193)

[parallel source code](./modules/open_digraph.py#L1226)

[Test source code](./tests/open_digraph_test.py#L311)

### Exercise 2 : 

icompose and compose

```py
class open_digraph:
    ...
    def icompose(self, f1):
        """
        Composes the current directed graph with another graph.

        The resulting graph is stored in the current instance.

        :f1: The graph to compose with the current graph.

        The composed graph, which is stored in the current instance.

        Notes:
           - The composition is performed by connecting the outputs of the current graph to the inputs
             of the other graph, preserving the connections between the nodes.
           - The IDs of the nodes in the composed graph are shifted to avoid conflicts between the
             IDs of the two graphs.
        """
        # so f1is not modified
        f = f1.copy()

        if self == open_digraph.identity(len(f.get_output_ids())):
            # cannot do self = ...
            self.set_inputs(f.get_input_ids())
            self.set_outputs(f.get_output_ids())
            self.set_nodes(f.get_id_node_map())
            return self
        if f == open_digraph.identity(len(self.get_input_ids())):
            return self

        M1: int = self.max_id()
        M2: int = f.max_id()

        if M1 > M2:
            Max: int = M1
            Min: int = f.min_id()
        else:
            Max: int = M2
            Min: int = self.min_id()

        # Shift all ids of self so there is no conflict
        self.shift_indices(Max-Min+1)

        inputs = self.get_input_ids().copy()
        outputs = f.get_output_ids().copy()
        assert len(inputs) == len(
            outputs), "The graph must have the same amount of inputs as the other's outputs"

        self.get_id_node_map().update(f.get_id_node_map())

        # parent to child directly
        for inp, outp in zip(inputs, outputs):
            parents = list(self.get_node_by_id(outp).get_parents().keys())
            children = list(self.get_node_by_id(inp).get_children().keys())

            self.remove_node_by_id(inp)
            # self.remove_input_id(inp)
            self.remove_node_by_id(outp)
            self.add_edge(parents[0], children[0])
            # self.add_edge(parents[0], inp)
        self.set_inputs(f.get_input_ids())
        return self

    @classmethod
    def compose(cls, f1, f2):
        """
        Composes two directed graphs.

        f1: The first graph to compose.
        f2: The second graph to compose.

        returns: The composed graph resulting from the composition of f1 and f2.
        """
        return f1.copy().icompose(f2)
```
[icompose source code](./modules/open_digraph.py#L1313)

[composesource code](./modules/open_digraph.py#L1375)

[Test source code](./tests/open_digraph_test.py#L362)

### Exercise 3 :

identity
```py
class open_digraph:
    ...
    @classmethod
    def identity(cls, n):
        """
        Creates an identity directed graph with n nodes.

        This class method creates an identity directed graph with n nodes, where each node has a single input
        and a single output. The inputs and outputs are labeled sequentially as 'i0', 'i1', ..., 'in-1' and
        'o0', 'o1', ..., 'on-1', respectively.

        :n: the number of nodes in the identity graph.

        returns an identity directed graph with n nodes, each node having a single input and a single output.
        """
        g = cls.empty()
        inputs, outputs = [], []
        for i in range(n):
            in_id = g.add_node(label=f"i{i}")
            inputs.append(in_id)
            out_id = g.add_node(label=f"o{i}", parents={in_id: 1})
            g[in_id].add_parent_id(out_id)
            outputs.append(out_id)
        g.set_inputs(inputs)
        g.set_outputs(outputs)
        return g
```
[source code](./modules/open_digraph.py#L1238)

### Exercise 4 :

At fist, we did not understand the instructions, we looked for the strongly connected part.
We discovered a the last moment that we simply had to find the disjointed parts. 

The algorithm may therefore not be optimal because we didnot have time to discuss.

connected_components
```py
class open_digraph:
    ...
    def connected_components(self) -> Tuple[int, Dict]:
        """
            Determines the connected components of the directed graph.
            
        Returnsa a Tuple[int, Dict]: A tuple containing two elements:
            - The number of connected components in the graph.
            - A dictionary mapping each node ID to its corresponding component ID.
        """
        # Initialize component IDs for each node
        componant_id = {n: i for i, n in enumerate(self.get_node_ids())}

        # Determine connected components
        changed = True
        while changed:
            changed = False
            for nodeid in componant_id:
                # Check children for component ID updates
                for c_id in self[nodeid].get_children():
                    if componant_id[c_id] < componant_id[nodeid]:
                        changed = True
                        componant_id[nodeid] = componant_id[c_id]

                # Check parents for component ID updates
                for p_id in self[nodeid].get_parents():
                    if componant_id[p_id] < componant_id[nodeid]:
                        changed = True
                        componant_id[nodeid] = componant_id[p_id]

        # Reassign component IDs to ensure consecutive integers starting from 0
        id_usesed_for_componant_id = {}
        count = 0
        for k in componant_id.values():
            if k not in id_usesed_for_componant_id:
                id_usesed_for_componant_id[k] = count
                count += 1
        componant_id = {k: id_usesed_for_componant_id[v] for k, v in componant_id.items()}

        return (count, componant_id)
```

[source code](./modules/open_digraph.py#1487)

[Test source code](./tests/open_digraph_test.py#450)

[source code of stronglyconnected componant](./modules/open_digraph.py#1262)

### Exercise 5 :

open_digraph

```py
class open_digraph:
    ...
    def open_digraphs(self):
        """
        Decomposes a directed graph into open digraphs with inputs and outputs.
        
        See extract_sub_graph
        
        This function decomposes a directed graph into a list of open digraphs, each containing
        inputs and outputs. It first identifies strongly connected components in the graph and then
        separates them into distinct open digraphs. Inputs and outputs are added to each open digraph
        based on the connections between nodes.

        Returns: List[open_digraph] each representing a distinct strongly connected component of the input graph.

        Notes:
            - Each open digraph in the list contains inputs and outputs, making it suitable for further analysis or processing.
            - Inputs and outputs are added to each open digraph based on the connections between nodes and their respective component IDs.
            - The resulting list contains open digraphs, which can be used independently or together for further computations.

        """
        # Number of connected components and the dictionary of all the nodes ids with the id of the component
        # connected : Dict[int, int]
        _, connected = self.connected_components()
        # Dictionnary of graph's id with its nodes
        digraphs_nodes: Dict[int, List[List[int], List[int], List[node]]] = {}

        for node_id, connexion_id in connected.items():
            new_node: node = self.get_node_by_id(node_id).copy()
            if connexion_id in digraphs_nodes:
                digraphs_nodes[connexion_id][2].append(new_node)
            else:
                digraphs_nodes[connexion_id] = [[], [], [new_node]]

            # Try to add inputs
            for parent_id in new_node.get_parents():
                if connected[parent_id] != connexion_id:
                    parent = self.get_node_by_id(parent_id).copy()
                    parent.set_parents({})
                    parent.set_children({node_id: 1})

                    digraphs_nodes[connexion_id][0].append(parent_id)
                    digraphs_nodes[connexion_id][2].append(parent)

            # Try to add outputs
            for child_id in new_node.get_children():
                if connected[child_id] != connexion_id:
                    child = self.get_node_by_id(child_id).copy()
                    child.set_children({})
                    child.set_parents({node_id: 1})

                    digraphs_nodes[connexion_id][1].append(child_id)
                    digraphs_nodes[connexion_id][2].append(child)

        # Starting output and input added
        for inp in self.get_input_ids():
            digraphs_nodes[connected[inp]][0].append(inp)
        # Starting output and input added
        for outp in self.get_output_ids():
            digraphs_nodes[connected[outp]][1].append(outp)

        # Final result
        digraphs: List[open_digraph] = []
        for connexion_nodes in digraphs_nodes.values():
            digraphs.append(
                open_digraph(connexion_nodes[0],
                             connexion_nodes[1],
                             connexion_nodes[2]))

        return digraphs
```

[source code](./modules/open_digraph.py#)

[Test source code](./tests/open_digraph_test.py#507) and [Test extract](./tests/open_digraph_test.py#450)
