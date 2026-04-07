import numpy as np
from scipy.optimize import linprog

def simplex(d, A, b):
    """ Solve
        min_z <d, z> s.t. Az = b and z >=0

        Leverages the scipy optimization toolbox
        https://scipy.github.io/devdocs/reference/generated/scipy.optimize.linprog.html
    """

    assert(len(np.shape(d)) == 1)
    assert(len(np.shape(b)) == 1)
    assert(len(np.shape(A)) == 2)

    assert(np.size(b) == np.shape(A)[0])
    assert(np.size(d) == np.shape(A)[1])

    res = linprog(d, A_eq=A, b_eq=b)

    return res.x
