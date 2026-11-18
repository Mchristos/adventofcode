from fastcore.utils import *
sortint = lambda lst: L(lst).map(int).sorted()
def solve_a(data):
    lines = data.splitlines()
    xs, ys = zip(*[l.split() for l in lines])
    return sum([abs(y - x) for x, y in zip(sortint(xs), sortint(ys))])
import numpy as np
def np_solve_a(data):
    x, y = np.array([l.split() for l in data.splitlines()], int).T
    return int(np.abs(np.sort(x) - np.sort(y)).sum())