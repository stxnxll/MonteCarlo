#FUNCTION propgate(rng, input(kind, value), func, n_samples ):
#samples= empty list
#for each specification in inputs
#kind= first element of the specification, for example normal, poisson, etc
#if kind is "constant": draw n_samples copies of the value
#if kins is "normal". drav n_samples of normal values
#if kind is "poisson": draw n_samples of poisson values
#if kind is "empirical": draw n_samples from observations
#else 
#raise error "unknowm input type"
#add the drawn array to samples 
#return funktion applied to the whole samples array

from collections.abc import Callable
import numpy as np

def propagation(rng:np.random.generator,input: list[tuple[str,...]], func: Callable[..., np.ndarray], n_samples: int) -> np.ndarray:
    samples= []
    for spec in input:
        kind = spec[0] #reads the first column in the input list, which is a string that specifies the kind
        if kind == "constant":
            values = np.full(n_samples, spec[1]) # an array of the constant value n times
        elif kind == "normal":
            values = rng.normal(spec[1], spec[2], size = n_samples) #generates a normal distribution with mean= spec[1] and std= spec[2]
        elif kind == "poisson":
            values = rng.poisson(lam = spec[1], size = n_samples)
        elif kind == "empirical": # for empircal spec[1] an array of all the measured data points
            values = rng.choice(spec[1], size= np_samples, replace= True)
        else:
            raise "ValueError(f"Unknown input type: {kind}")

        samples.append(values)

        return np.asarray(func*(samples))

        