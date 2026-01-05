'''import sys 
x = int(sys.argv[1])
y = int(sys.argv[2])
print(type(x))
print(type(y))
z = x + y
print(z)

import numpy as np
import array as a 
x = a.array('i',[])
n = int(input('enter length of array: '))
for i in range(n):
    x.append(int(input('enter value: ')))

for i in range(n):
    print('value of i is :',x[i])


z = int(input('entr value to search'))

for i in x:
    if i == z:
        print('value found at index :',x.index(i))
        break'''

import numpy as np 
y = np.array([ [1,2,3,4,5], [2,3,4,5,6]
            ])
x = y.reshape(4, 2)
print(x)
