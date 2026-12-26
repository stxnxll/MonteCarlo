from collections.abc import Callable
from typing import Any
import numpy as np


class RandomInput:
    """Basic class for representing random variables""" 
    def sample(self, rng: np.random.Generator) -> Any:
        """ Each type of input defines its own version of a sample

        Args:
            rng (np.random.Generator): Random number generator

        Returns:
            Any: A sample fro the defined input
        """        
        ... 


class Constant(RandomInput):
    """An input that always has the same value"""    
    def __init__(self, value: float) -> None:
        """ Store constant value as attribute

        Args:
            value (float): any constant value
        """        
        self.value = value

    def sample(self, rng: np.random.Generator) -> float:
        """  returns the same constant value,

        Args:
            rng (np.random.Generator): Random number generator, not used but necesarry so the propagate function can treat it as other inputs

        Returns:
            float: returns the same constant value
        """        
        return self.value


class Empirical(RandomInput):
    """ An input of Empirical Data sets"""
    def __init__(self, data: list[float]) -> None:
        """Stores data points as attributes

        Args:
            data (list[float]): a list of messured data points
        """        
        self.data = data

    def sample(self, rng: np.random.Generator) -> float:
        """ samples value from data set with replacement.

        Args:
            rng (np.random.Generator): random number generator

        Returns:
            float: random data point from the list 
        """        
        return rng.choice(self.data, replace= True)


class Model(RandomInput):
    """Lets the user use their own defined model"""
    def __init__(self, model:Callable[[np.random.Generator], Any]) -> None:
        """store the defined function used to generate values

        Args:
            model (Callable[[np.random.Generator], Any]): A function that takes a random number generator and returns one value
        """        
        self.model = model
    
    def sample(self, rng: np.random.Generator) -> Any:
        """ samples a random value from the model 

        Args:
            rng (np.random.Generator): random number generator

        Returns:
            Any: Any specified value from the model
        """        
        return self.model(rng)