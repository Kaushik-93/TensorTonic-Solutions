import numpy as np
from numpy.linalg import norm


def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    a=np.asarray(a, dtype=float)
    b=np.asarray(b, dtype=float)
    norm_a=norm(a)
    norm_b=norm(b)
    if norm_a==0 or norm_b==0:
        return 0.0
    return np.dot(a,b)/(norm_a*norm_b)
        