# Monte Carlo error propagation 


## Why this exists

My function allows the user to error propagate using Monte Carlo error propagation. you can define your own model or call any of the models I defined. these include: Constant, Empirical, Normal, Uniform, and Poisson

## Installation
To install my package you have to close the repository, activate the conda environment "datf" and install with pip: pip install -e 


## Main API

- with the RandomInput blueprint, every input has a sample(rng) input
- A constant function, that returns the same constant, Empirical data where you type in your observations in an array, andit samples random datapoints, and Model(function) that calls your own defined function.
- The propagation function runs the defined sample function n_samples times, the sample function creates a sample ant the propagation function stores these random inputs in an array and runs all the values created through a defined function. leaving you with an array of randomly generated samples. 

## Minimal Example



```"from MonteCarlo.kinds import RandomInput
from MonteCarlo.propagation import propagate
import numpy as np
from MonteCarlo.kinds import Constant

rng= np.random.Generator

propagate(rng,[Constant(3.0)], lambda x: 2*x, 5)
```
array([6., 6., 6., 6., 6.])

