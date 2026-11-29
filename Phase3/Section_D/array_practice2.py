import numpy as np

array = np.array([10,20,30,40,50,60,70,80,90])

print(array[3])
print(array[-1])
print(array[1:4])

array = np.arange(10,100,10).reshape(3,3)
print(array)
print(array[1])

print(array[:,0])
print('-'*30)
print(array[::-1])

numbers = np.array([10, 20, 30, 40, 50, 60])

print(numbers[::2])
print(numbers[::-2])
print(numbers[1::2])