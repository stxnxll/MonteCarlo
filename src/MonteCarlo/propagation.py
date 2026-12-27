
from collections.abc import Callable
import numpy as np
from MonteCarlo.kinds import RandomInput

def propagate(rng:np.random.Generator,inputs: list[RandomInput], func: Callable[..., float], n_samples: int= 100000) -> np.ndarray:
    """Propagate uncertain inputs through a function by Monte Carlo sampling

    Args:
        rng (np.random.Generator): a random number generator np.random.Generator
        inputs (list[RandomInput]): a list of random inputs that are specified through a class.
        func (Callable[..., float]): a function to propagate the inputs through, it takes one argument per input, in the same order as inputs.
        n_samples (int): number of random values drawn per input, also the length of the resulting array. Defaults to 100000

    Returns:
        np.ndarray: an array of n_samples numbers, the value of func for each sample

    Example:
        >>> rng=np.random.default_rng(42)
        >>> propagate(rng,[Constant(3.0)], lambda x: 2*x, 5)
        array([6., 6., 6., 6., 6.])
    """    
    result = [] 
    for i in range(n_samples): # runs the sample function n_samples times
        values = [] 
        for x in inputs: 
            values.append(x.sample(rng)) # saves the sampled random number generated through the model
        result.append(func(*values)) # runs the values through the chosen function
    return np.asarray(result) 