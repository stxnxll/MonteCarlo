FUNCTION propgate(rng, input(kind, value), func, n_samples ):
samples= empty list
for each specification in inputs
kind= first element of the specification, for example normal, poisson, etc
if kind is "constant": draw n_samples copies of the value
if kins is "normal". drav n_samples of normal values
if kind is "poisson": draw n_samples of poisson values
if kind is "empirical": draw n_samples from observations
else 
raise error "unknowm input type"
add the drawn array to samples 
return funktion applied to the whole samples array