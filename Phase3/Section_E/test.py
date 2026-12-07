import pandas as pd
import numpy as np

def test1():
    players = {
        "Player": ["Alex", "John", "David", "Sam", "Mike"],
        "Kills": [15, 22, 8, 30, 18],
        "Deaths": [5, 10, 12, 7, 9],
        "Wins": [4, 5, 1, 6, 4]
    }

    df = pd.DataFrame(players)
    result = df[((df['Kills'] > 15) & (df['Deaths'] < 10) | (df['Wins'] > 5))]
    print(result)

def test2():
    players = {
        "Player": ["Alex", "John", "David", "Sam", "Mike"],
        "Kills": [15, 22, 8, 30, 18],
        "Deaths": [5, 10, 12, 7, 9],
        "Wins": [4, 5, 1, 6, 4]
    }

    df = pd.DataFrame(players)
    result = df.sort_values(by="Kills" , ascending=False)
    result2 = df.sort_values(by="Deaths" , ascending=True)

    print(result)
    print(result2)

def test3():

    players = {
        "Player": ["Alex", "John", "David", "Sam", "Mike"],
        "Kills": [15, 22, 8, 30, 18],
        "Deaths": [5, 10, 12, 7, 9],
        "Wins": [4, 5, 1, 6, 4]
    }

    df = pd.DataFrame(players)

    df['Total_Scores'] = df['Kills'] * 2 + df['Wins'] * 5

    performance = []
    for index,row in df.iterrows():
        if row['Total_Scores'] > 70:
            performance.append('Excelent')
        elif row['Total_Scores'] <70 and row['Total_Scores'] > 50:
            performance.append('Good')  
        else:
            performance.append('Average')    

    df['Performence'] = performance
    # print(df)

    status = np.where((df["Kills"]>= 20) & (df['Deaths'] <= 10), "Intermediate","Beginner")

    # for index,row in df.iterrows():
    #     if row['Kills'] >= 20 and row['Deaths'] < 10:
    #         status.append('Pro')
    #     elif row['Kills'] >= 15:
    #         status.append('Intermediat')
    #     else:
    #         status.append('Begener')

    df['Status'] = status

    print(df)

# def test4():

test3()