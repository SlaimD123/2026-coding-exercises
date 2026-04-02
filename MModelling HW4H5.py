# -*- coding: utf-8 -*-
"""
Created on Sun Mar  1 22:45:50 2026

@author: XSY
"""

import numpy as np

a1 = 2
a2 = 5
N = 10

Array = np.empty(N, dtype=object)

Array[0] = (a1+a2)/2

def f(k):
    s = a1*k**2-a2*k+1
    return s

for ii in range(1,10):
    Array[ii] =  f(Array[ii-1])

x1 = f(Array[0])
x2 = f(Array[1])
x7 = f(Array[6])

print(f(Array[0]))
print(f(Array[1]))
print(f(Array[6]))
