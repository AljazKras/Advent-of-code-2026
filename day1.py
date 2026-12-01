import numpy as np


data = np.loadtxt('day1_input.txt')


number,value = np.unique(data, return_counts=True)

idx = np.argsort(value)

print(np.prod(number[idx][-3:]))
