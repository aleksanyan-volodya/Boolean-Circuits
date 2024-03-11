#!../.venv/bin/python3
import random

def random_int_list(n: int, bound: int):
    """
    Generates a list of @n elements from 0 up to @bound (inclusive)
    """
    return [random.randint(0, bound) for _ in range(n)]

def random_int_diagonal(n: int, bound: int, matrix):
    """
    Sets random numbers between 0 and @bound along the diagonal of @matrix

    @n (int): Size of the matrix.
    @bound (int): Upper bound for generating random integers (inclusive).
    @matrix (list of list of int): 2D list representing the matrix.
    """
    for i in range(n):
        matrix[i][i] = random.randint(0, bound)

    return

def random_int_matrix(n: int, bound: int, null_diag=True):
    """ 
    Genrates a random matrix of size @n with values between 0 and @bound (inclusive),
    optionally allowing a null diagonal

    @n (int): Size of the matrix
    @bound (int): Upper bound for generating random integers (inclusive).
    @null_diag (bool, optional): If True, diagonal elements are set to zero. Default is True.
    """
    matrix = [random_int_list(n, bound) for _ in range(n)]

    if null_diag:
        random_int_diagonal(n, 0, matrix)

    return matrix

def random_symetric_int_matrix(n: int, bound: int, null_diag=True):
    """
    Generates a random symetric matrix of size @n with values bettween 0 and @bound (inclusive),
    optionally allowing a null diagonal

    @n (int): Size of the matrix
    @bound (int): Upper bound for generating random integers (inclusive).
    @null_diag (bool, optional): If True, diagonal elements are set to zero. Default is True.
    """
    matrix = [[0]*n for i in range(n)]

    # Not diagonal elements
    for i in range(n-1):
        for j in range(i+1, n):
            matrix[i][j] = random.randint(0, bound)
            matrix[j][i] = matrix[i][j]

    # Diagonal elements
    if not null_diag:
        random_int_diagonal(n, bound, matrix)

    return matrix

def random_oriented_int_matrix(n: int, bound: int, null_diag=True):
    """
    Generates a random oriented integer matrix of size @n with values bettween 0 and @bound (inclusive),
    optionally allowing a null diagonal

    @n (int): Size of the matrix
    @bound (int): Upper bound for generating random integers (inclusive).
    @null_diag (bool, optional): If True, diagonal elements are set to zero. Default is True.
    """
    matrix = [[0]*n for i in range(n)]

    # Not diagonal elements
    for i in range(n-1):
        for j in range(i+1, n):

            # randomly picks wheter [i][j] will be set to 0 or [j][i]
            if random.random() <= 0.5:
                i, j = j, i

            matrix[i][j] = random.randint(0, bound)

            # If 0 then try to set random number to the other edge
            if not matrix[i][j]: 
                matrix[j][i] = random.randint(0, bound)

    # Diagonal elements
    if not null_diag:
        random_int_diagonal(n, bound, matrix)

    return matrix

def random_dag_int_matrix(n, bound, null_diag=True, connected=False):
    """
    Generates a random DAG integer matrix of size @n with values bettween 0 and @bound (inclusive),
    optionally allowing a null diagonal, with the option to make it connected.
    If connected is True, the matrix represents a DAG with all nodes connected.
    Otherwise, a normal triangular matrix is generated. 

    @n (int): Size of the matrix.
    @bound (int): Upper bound for generating random integers (inclusive).
    @null_diag (bool, optional): If True, diagonal elements are set to zero. Default is True.
    @connected (bool, optional): If True, generates a connected DAG using DFS. Default is False.
    """
    matrix = [[0]*n for i in range(n)]

    def dfs(node):
        """
        DFS to connect nodes in a random order
        """
        visited[node] = True

        # Consider only not visited nodes
        neighbors = [i for i in range(node, n) if not visited[i]]

        random.shuffle(neighbors)

        # At least 1 neighbor
        for neighbor in neighbors[:random.randint(1, n-node)]:
            matrix[node][neighbor] = random.randint(1, bound)
            dfs(neighbor)

    # Connect all nodes using DFS
    if connected:
        #Visited nodes
        visited = [False]*n     

        for node in range(n):
            if not visited[node]:
                dfs(node)
    
    # Generate a normal triangular matrix
    else:
        for i in range(n-1):
            for j in range(i+1, n):
                matrix[i][j] = random.randint(0, bound)

    # Diagonal elements
    if not null_diag:
        random_int_diagonal(n, bound, matrix)

    return matrix

def random_matrix(n, bound,
                  null_diag=False,
                  undirected=False,
                  oriented=False,
                  dag=False):
    """
    TODO Docu:
    """
    # Just an assert but will be modified after
    # THERE IS NO ASSERT

    if undirected:
        return random_symetric_int_matrix(n, bound, null_diag)

    elif oriented:
        if dag:
            return random_dag_int_matrix(n, bound, null_diag, connected=False)
        else:
            return random_oriented_int_matrix(n, bound, null_diag)

    else:
        return random_int_matrix(n, bound, null_diag)

def random_inputs_outputs(matrix, inputs=0, outputs=0):
    """
    TODO Docu
    function 
    """
    n = len(matrix)
    assert(inputs+outputs <= n)

    node_set = set(range(n))

    inputs_list = random.sample(node_set, inputs)
    node_set -= set(inputs_list)

    outputs_list = random.sample(node_set, outputs)

    for j in range(n):
        for inp in inputs_list:
            matrix[j][inp] = 0
        for outp in outputs_list: 
            matrix[outp][j] = 0

    return [inputs_list, outputs_list]