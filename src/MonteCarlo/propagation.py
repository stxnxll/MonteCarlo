
from collections.abc import Callable
import numpy as np

def propagate(rng:np.random.Generator,inputs: list[tuple[str,...]], func: Callable[..., np.ndarray], n_samples: int= 100000) -> np.ndarray:
    """Propagate uncertain inputs through a function by Monte Carlo sampling

    Args:
        rng (np.random.Generator): a random number generator np.random.Generator
        inputs (list[tuple[str,...]]): a list of tuples: first specification is the kind of data in quotes, the data type must be one of these five kinds:
            ("constant", the constant value) , ("normal", mean, std) , ("poisson", mean ) , ("empirical", an array of the data points) empirical observations are sampled with replacement, ("uniform" , lower bound , upper bound)
        func (Callable[..., np.ndarray]): a function to propagate the inputs through, it takes one argument per input, in the same order as inputs. Must work on full numpy arrays
        n_samples (int): number of random values drawn per input, also the length of the resulting array. Defaults to 100000

    Raises:
        ValueError: If kind is not recognized

    Returns:
        np.ndarray: an array of n_samples numbers, the value of func for each sample

    Example:
        >>> rng=np.random.default_rng(42)
        >>> propagate(rng, [("constant", 2.0), ("constant", 3.0)], lambda x, y: x * y, 4)
        array([6., 6., 6., 6.])
    """    
    samples= []
    for spec in inputs:
        kind = spec[0] #reads the first element in the input list, which is a string that specifies the kind
        if kind == "constant":
            values = np.full(n_samples, spec[1]) # an array of the constant value n times
        elif kind == "normal":
            values = rng.normal(spec[1], spec[2], size = n_samples) #generates a normal distribution with mean= spec[1] and std= spec[2]
        elif kind == "poisson":
            values = rng.poisson(lam = spec[1], size = n_samples)
        elif kind == "empirical": # for empircal spec[1] an array of all the measured data points
            values = rng.choice(spec[1], size= n_samples, replace= True)
        elif kind == "uniform":
            values = rng.uniform(spec[1] , spec[2] , size= n_samples)  #spec[1] and spec[2] are the lower and upper bounds ex. -1 , 1
        else:
            raise ValueError(f"Unknown input type: {kind}")

        samples.append(values)

    return np.asarray(func(*samples))


def propagate(rng, input, function nsamples):
samples =[]
for i in range (nsamples):
    for x in inputs:
        values= x.sample(rng)
samples.append(values)
return np.asarray(function(*samples))