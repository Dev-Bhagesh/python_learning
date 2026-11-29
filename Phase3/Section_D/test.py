import numpy as np

def test1():
    a = np.array([10,20,30,40])
    b = np.array([2,4,6,8])

    added = a + b
    multi = a * b
    print(added)
    print(multi)
    avg_a = np.mean(a)
    max_a = max(a)
    min_a = min(a)
    max_b = max(b)
    min_b = min(b)
    print(min_a)
    print(max_a)
    print(avg_a)
    print(max_b)
    print(min_b)

    square_a = a ** 2
    print(square_a)

def test2():
    lap_times = np.array([92, 88, 95, 84, 101, 89, 97])
    below_90 = lap_times[lap_times < 90]
    count_bellow = (lap_times < 90).sum()
    print(count_bellow)
    print(below_90)
    greter_90 = lap_times[lap_times > 90]
    count_greter = (lap_times > 90).sum()
    print(count_greter)
    print(greter_90)
test2()