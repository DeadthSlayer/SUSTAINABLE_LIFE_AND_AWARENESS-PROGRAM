import pandas as pd
df1=pd.read_csv("quiz.csv",names=["question","answer"])
question=list(df1["question"])
answer=list(df1["answer"])
q=0
n=5
while n>0:
    for i in question:
        q+=1
        print(f"{q}: {i}")
        ans_gave=input("enter answer:-").upper()
        x=question.index(i)
        if ans_gave==answer[x]:
            print("correct answer!!!!🥳🥳")
            n-=1
        else:
            print('wrong answer')
            n-=1