# -*- coding: utf-8 -*-
"""
Created on Sun Feb  8 18:13:07 2026

@author: XSY
"""

a1 = 2
a2 = 5
N = 13

sequence = [a1, a2]

for i in range(2, N):
    value = sequence[i - 1] + sequence[i - 2]
    sequence.append(value)
    
a13 = sequence[12]

S = 0
for value in sequence:
    S += 5*value
    
print(a1)
print(a2)
print(a13)
print(S)