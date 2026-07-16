# EVOLVE-BLOCK-START
def approximate(x: float) -> float:
    """
    Approximate the sine function for a given input x in the range [-pi, pi].

    Use only arithmetic operations, constants, polynominals or rational functions. 
    Do not use the built-in sine function or any direct imports of it.
    Calling standard trigonometric implementations is forbidden.
    """
    x2 = x*x

    # Taylor polynomal approximation of sine degree 7

    return x * (1.0 - x2 / 6.0 + (x2*x2) / 120.0 - (x2*x2*x2) / 5040.0)


# EVOLVE-BLOCK-END
