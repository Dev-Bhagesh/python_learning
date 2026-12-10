import pandas as pd

def test1():
    weights = [60,905,69]

    seris = pd.Series(weights)
    print(seris)
    print(seris.dtype)
    print(type(seris))

def test2():
    pokemon = {
        "Name":["Pikachu","Charizard","Vinasaur","Blastoise"],
        "Type":["Electric","Fire","Grass","Water"],
        "Weight":[60,905,999,910]
    }

    pokedf = pd.DataFrame(pokemon)

    print(pokedf)

def test3():
    scores = ['Max','Luis','Alonzo']
    s = pd.Series(scores)
    # print(s)

    s2 = pd.Series(scores,index=["P1","P2","P3"])
    print(s2)
    
    players ={
        "Players":['Messi','Ronaldo','Naymar'],
        "Goals":[915,975,500],
        "Age":[39,41,35]
    }

    df = pd.DataFrame(players)
    print(df)

def test4():

    players = {
        "Player": ["Alex", "John", "David", "Sam", "Mike"],
        "Kills": [15, 22, 8, 30, 18],
        "Deaths": [5, 10, 12, 7, 9],
        "Wins": [3, 5, 1, 6, 4]
    }

    df = pd.DataFrame(players)

    print(df[(df['Kills'] > 15) & (df['Wins'] > 3)])

    # print(df)
    # print(df['Kills'])
    # print(df.head(3))
    # print(df.iloc[0:2])

def test5():
    players = {
        "Player": ["Alex", "John", "David", "Sam", "Mike"],
        "Kills": [15, 22, 8, 30, 18],
        "Deaths": [5, 10, 12, 7, 9],
        "Wins": [3, 5, 1, 6, 4]
    }

    df = pd.DataFrame(players)
    print(df[(df['Deaths'] < 10) | (df['Wins'] > 4)])

def test6():
    players = {
        "Player": ["Alex", "John", "David", "Sam", "Mike"],
        "Kills": [15, 22, 8, 30, 18],
        "Deaths": [5, 10, 12, 7, 9],
        "Wins": [4, 5, 1, 6, 4]
    }

    df = pd.DataFrame(players)

    # print(df.sort_values(by=['Deaths'] , ascending=True))
    print(df.sort_values(by=['Wins','Kills'] , ascending=[True,False]))

def test7():
    movies = {
        "Movie": ["Interstellar", "Inception", "Avatar", "Titanic", "Joker"],
        "Rating": [8.7, 8.8, 7.9, 7.9, 8.3],
        "Views": [95000, 120000, 150000, 80000, 110000],
        "Duration": [169, 148, 162, 195, 122]
    }

    df = pd.DataFrame(movies)
    # print(df[df['Rating'] > 8])
    # print('='*20)
    # print(df[df['Views'] > 100000])
    total_views = sum(df["Views"])
    # print(total_views)
    avg_rating = sum(df['Rating'])/5
    # print(avg_rating)

    # print('************ Movies With Heigest Views *************')
    # print(df.sort_values(by=['Rating'],ascending=False))
    # print("-"*50)
    # print(df.sort_values(by=['Duration']))
    # print("-"*50)
    # print(df.sort_values(by=['Views'],ascending=False))

    popular_M = pd.DataFrame(df[(df['Rating'] > 8) & (df["Views"] > 90000)])
    # print(popular_M.sort_values(by=['Views'] , ascending=False))
    print(df.sort_values(by=['Rating'] , ascending=False).head(1))
    print(df.sort_values(by=['Rating'],ascending=True).head(1))
test7()