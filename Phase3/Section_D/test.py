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

def test3():
    speeds = np.array([180, 215, 198, 240, 175, 225, 205, 190])
    greater_200 = speeds[speeds>=200]
    total_count = (speeds>=200).sum()
    avg = (greater_200).sum()/total_count
    print(greater_200)
    print(avg)
    print(total_count)

def test4():
    arr = np.array([
        [10,20,30],[40,50,60]
    ])

    print(arr.shape)
    print(arr.ndim)
    print(arr.size)

    arr2 = np.arange(1,13)
    reshaped_arr = arr2.reshape(2,2,3)
    print(reshaped_arr)
    print(reshaped_arr.ndim)
    print(reshaped_arr.shape)

def test5():
    players = np.array([
    [10, 20, 30, 40],
    [50, 60, 70, 80],
    [90, 100, 110, 120]
    ])

    greter_50 = players[players >= 50]
    count = (players >= 50).sum()
    print(f'Total elements greater then 50 : {count}')
    print(greter_50)
    print(greter_50.shape)
    print(greter_50.ndim)
    reshaped = greter_50.reshape(4,2)
    print(reshaped)
    print(reshaped.shape)
    print(reshaped.ndim)

    avg = greter_50.sum() / greter_50.size
    print(avg) 

def test6():
    lap_time = np.array([90,85,100,75,95])

    print(lap_time + 5)
    print(lap_time - 10)
    print(lap_time * 2)
    print(lap_time / 5)
    print(lap_time ** 2)

def test7():
    num = np.array([-4, -9, 16, 25, 36])

    print(np.abs(num))
    print(np.square(num))
    print(np.sqrt(num))

def test8():
    scores = np.array([
    [80, 90, 70],
    [60, 85, 95],
    [75, 65, 90]
    ])

    print(np.sum(scores))
    print(np.max(scores))
    print(np.min(scores))
    print(np.average(scores))
    print(np.sum(scores,axis=0))
    print(np.sum(scores,axis=1))

def test9():
    player1 = np.array([50, 50, 50, 50, 50])
    player2 = np.array([10, 30, 50, 70, 90])

    scores = np.array([20, 30, 40, 50, 60, 70, 80])

    # print(np.var(player1))
    # print(np.var(player2))
    print(np.mean(scores))
    print(np.var(scores))
    print(np.std(scores))
    print(np.round(np.std(scores),2))

def test10():
    a = np.array([
        [2, 4],
        [6, 8]
    ])

    b = np.array([
        [1, 3],
        [5, 7]
    ])

    print(a+b)
    print(a-b)
    print(a * b)
    print(a @ b)

def test11():
    a = np.array([3, 5, 7])
    b = np.array([2, 4, 6])
    print(a @ b)
    print(np.dot(a,b))

def test12():
    matrix = np.array([
        [10, 20],
        [30, 40],
        [50, 60]
    ])

    print(matrix)
    print(matrix.shape)
    # print(matrix.T)
    transpos = np.transpose(matrix)
    print(transpos)
    print(transpos.shape)
    

test12()