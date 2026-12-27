import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    # Write code here

    result = 0.0
    x = np.array(x)
    y =np.array(y)

    for i in range(len(x)):
        result = np.sum(x * y)
    
    pass

    return result