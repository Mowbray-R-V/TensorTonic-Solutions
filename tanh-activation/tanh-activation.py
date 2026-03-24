import numpy as np

def tanh(x):

    x =  np.array(x,dtype=float)
    tanh = (np.exp(x) - np.exp(-x))/(np.exp(x) + np.exp(-x))
    return tanh