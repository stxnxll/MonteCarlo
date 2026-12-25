import numpy as np
from collections.abc import Callable

class Uniform:
    def __init__(self, low: float , high: float) -> None:
        """  store lower and upper bounds as attributes

        Args:
            low (float): lower bound
            high (float): upper bound
        """       
        self.low = low
        self.high = high

    def sample(self, rng: np.random.Generator) -> float:
        """draw random numbers using the provided upper and lower bounds by sample

        Args:
            rng (np.random.Generator): 

        Returns:
            float: a random decimal between upper and lower bound
        """        
        return rng.uniform(self.low, self.high)


class Poisson:
    def __init__(self, lam: float) -> None:
        """store mean as attribute

        Args:
            lam (float): the mean Lambda
        """        
        self.lam = lam

    def sample(self, rng: np.random.Generator) -> int:
        """draw random numbers using the mean to draw samples

        Args:
            rng (np.random.Generator):

        Returns:
            int: the count
        """        
        return rng.poisson(self.lam)