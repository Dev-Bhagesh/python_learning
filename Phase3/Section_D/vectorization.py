import numpy as np
a = np.array([5,10,15,20])
b = np.array([2,4,6,8])
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a * 5)
print(b ** 2)
print('-'*50)
prices = np.array([100,200,300,400])
print(prices + 50)

marks = np.array([45,60,75,90])
bonus = np.array([5,10,5,10])

# print(marks + bonus)
print(marks)
final_marks = marks+bonus
print(final_marks)
print(f'Pecentage of each student : {final_marks/100 * 100}')
passed = final_marks>= 70
print(passed)
print(final_marks[passed])
