import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    pmf=[np.where(i==1,p,1.0-p) for i in x]
    variance=p*(1.0-p)
    mean=p
    return {
        "pmf":pmf,
        "mean":mean,
        "variance":variance
    }