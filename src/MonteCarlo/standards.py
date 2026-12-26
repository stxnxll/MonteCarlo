import numpy as np
from MonteCarlo.kinds import RandomInput
class Uniform(RandomInput):
    def __init__(self, low: float , high: float) -> None:
        """  store lower and upper bounds as attributes

        Args:
            low (float): lower bound
            high (float): upper bound
        """       
        self.low = low
        self.high = high

    def sample(self, rng: np.random.Generator) -> float:
        """draw random number using the provided upper and lower bounds by sample

        Args:
            rng (np.random.Generator):  random number generator

        Returns:
            float: a random decimal between upper and lower bound
        """        
        return rng.uniform(self.low, self.high)


class Poisson(RandomInput):
    def __init__(self, lam: float) -> None:
        """store mean as attribute

        Args:
            lam (float): the mean Lambda
        """        
        self.lam = lam

    def sample(self, rng: np.random.Generator) -> int:
        """draw random number using the mean to draw sample

        Args:
            rng (np.random.Generator): random number generator

        Returns:
            int: the count
        """        
        return rng.poisson(self.lam)


class Normal(RandomInput):
    
    def __init__(self, mean:float, std:float) -> None:
        """store mean and std as attributes

        Args:
            mean (float): a mean
            std (float): a standard deviation
        """        
        self.mean = mean
        self.std = std

    def sample(self, rng: np.random.Generator) -> float:
        """draw random number using the provided mean and std by calling the `sample` method

        Args:
            rng (np.random.Generator): random number generator

        Returns:
            float: normal distributed value
        """        
        return rng.normal(self.mean, self.std)