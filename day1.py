import numpy as np


data = np.loadtxt('day1_input.txt')


number,value = np.unique(data, return_counts=True)

idx = np.argsort(value)


print(f"Most common: {np.prod(number[idx][-3:])}, least common: {np.prod(number[idx][:3])}")
