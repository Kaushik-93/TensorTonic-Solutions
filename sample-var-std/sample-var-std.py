import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    n=len(x)
    x_bar=np.mean(x)
    sum=0
    for i in range(n):
        sum+=np.square(x[i]-x_bar)
    variance=(1/(n-1))*sum
    sd=np.sqrt(variance)
    return {
        "variance":variance,
        "standard_deviation":sd
    }