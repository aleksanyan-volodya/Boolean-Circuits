from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .open_digraph import open_digraph

import random
from typing import List, Callable, Dict


class FromAdjencyMatrix:

    @classmethod
    def graph_from_adjacency_matrix(cls: open_digraph, matrix):
        """
        Transforms the adhjancy matrix @matrix into a graph (open_digraph) ,
        and returns the tranformed graph without inputs nor outputs
        """
        n = len(matrix)
        g = cls.empty()
        for i in range(n):
            g.add_node(label=f"n{i}")
        for i in range(n):
            for j in range(n):
                for _ in range(matrix[i][j]):
                    g.add_edge(i, j)
        return g


class ToAdjencyMatrix:
    def adjacency_matrix(self: open_digraph) -> List[List[int]]:
        """
        Generates an adjacency matrix of the graph,
        Ignores inputs and outputs

        Returns:
        matrix (List[List[int]]): Adjacency matrix of the graph

        """
        # Get nodes ids whitout inputs and outputs, assigned to unique integer
        node_index_map: Dict[int, int] = self.assign_unique_integers()

        # Pre-allocation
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


def random_integer(lower, upper, gen): return int(
    gen() * (upper - lower + 1)) + lower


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


def random_int_diagonal(n: int, bound: int, matrix: List[List[int]], number_generator: Callable[[], float] = random.random) -> None:
    """
    Sets random numbers between 0 and @bound along the diagonal of @matrix

    Parameters:
    <n> (int): The number of elements to generate
    <bound> (int): The upper bound (inclusive)
    <matrix> (List[List[int]]): 2D list representing the matrix

    [number_generator] (Callable[[], float], optional): The random number generator function
        Default is random.random
    """
    for i in range(n):
        matrix[i][i] = random_integer(0, bound, number_generator)

    return


def random_int_matrix(n: int, bound: int, null_diag: bool = True, number_generator=random.random) -> List[List[int]]:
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
    matrix: List[List[int]] = [random_int_list(
        n, bound, number_generator) for _ in range(n)]

    if null_diag:
        random_int_diagonal(n, 0, matrix, number_generator)

    return matrix


def random_symetric_int_matrix(n: int, bound: int, null_diag: bool = True, number_generator=random.random) -> List[List[int]]:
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
        # Visited nodes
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


def random_matrix(n: int, bound: int, null_diag: bool = False,
                  undirected: bool = False, oriented: bool = False, dag: bool = False,
                  number_generator: Callable[[], float] = random.random) -> List[List[int]]:
    """
    Generates a random matrix based on the specified parameters
    The matrix can be loop-free, undirected, oriented, or a DAG
    The matrix contains random integers ranging from 0 to @bound.

    Parameters:
    <n> (int): The number of elements to generate
    <bound> (int): The upper bound (inclusive)

    [null_diag] (bool, optional): If True, diagonal elements are set to zero
        Default is True
    [undirected] (bool, optional): Whether to generate an undirected matrix
        Default is False
    [oriented] (bool, optional): Whether to generate an oriented matrix
        Default is False
    [dag] (bool, optional): Whether to generate a Directed Acyclic Graph (DAG)
        Default is False
    [number_generator] (Callable[[], float], optional): The random number generator function
        Default is random.random

    Returns:
    List[List[int]]: A random matrix based on the specified parameters

    Note:
    - If both undirected and oriented are set to True, the function will prioritize oriented
    - If oriented is True and dag is True, the function will generate a random DAG
    - If none of the above conditions are met, a general random integer matrix will be generated
        """

    if undirected:
        return random_symetric_int_matrix(n, bound, null_diag, number_generator)
    elif dag:
        return random_dag_int_matrix(n, bound, null_diag, number_generator, connected=False)
    elif oriented:
        return random_oriented_int_matrix(n, bound, null_diag, number_generator)
    else:
        return random_int_matrix(n, bound, null_diag, number_generator)


def random_inputs_outputs(matrix: List[List[int]], bound: int,
                          inputs: int = 0, outputs: int = 0,
                          number_generator: Callable[[], float] = random.random) -> None:
    """
    Adds random inputs and outputs to the given matrix

    Parameters:
    <matrix> (List[List[int]]): 2D list representing the matrix
    <bound> (int): The upper bound (inclusive)

    [inputs] (int, optional): The number of input nodes to add
        Default is 0
    [outputs] (int, optional): The number of output nodes to add
        Default is 0
    [number_generator] (Callable[[], float], optional): The random number generator function
        Default is random.random
    """
    assert (inputs >= 0)
    assert (outputs >= 0)
    assert (bound >= 0)

    n: int = len(matrix)

    # input's children
    for _ in range(inputs):
        matrix.append(random_int_list(n, bound, number_generator))

    n += inputs
    for i in range(n):
        # input's parents
        matrix[i] += [0]*inputs
        # output's parents
        matrix[i] += random_int_list(outputs, bound, number_generator)

    n += outputs
    # output's children
    for _ in range(outputs):
        matrix.append([0]*n)

    return


if __name__ == '__main__':
    ...
