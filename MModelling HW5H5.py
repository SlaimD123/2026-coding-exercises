# -*- coding: utf-8 -*-
"""
Created on Sun Mar  8 22:03:43 2026

@author: XSY
"""

import numpy as np

a1 = 2
a2 = 5
N = 10000

x1 = 1
x2 = -3

Array = np.empty(N, dtype=object)

def f(k):
    s = a1*k**2-a2*k+1
    return s

for i in range(0,5):
    r1 = f(x1)*f(x2)
    if r1 < 0:
        Array[i] = (x1+x2)/2
        r2 = f(Array[i])
        if r2 == 0:
            print("Root: ", Array[i])
            break
        if r2 < 0:
            x1 = Array[i]
        
        else:
            x2 = Array[i]
    else:
        print("Choose correct x1 and x2.")
        break 

x_bi3 = Array[2]       
x_bi5 = Array[4]
print("The 3rd iteration:", x_bi3)   
print("The 5th iteration:", x_bi5)       

truevalue1 = (a2+np.sqrt((a2)**2 - 4*(a1)*1))/(2*a1)
truevalue2 = (a2-np.sqrt(a2**2 - 4*a1*1))/(2*a1) 
    
E1 = abs(truevalue1-round(x_bi3, 3))        
E2 = abs(truevalue2-round(x_bi3, 3))    
E3 = abs(truevalue1-round(x_bi5, 3))        
E4 = abs(truevalue2-round(x_bi5, 3))    
print(E1)
print(E2)
print(E3)
print(E4)