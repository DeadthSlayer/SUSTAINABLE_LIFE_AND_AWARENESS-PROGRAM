import pandas as pd
df=pd.read_csv('waste.csv',names=['waste','bin_colour'])
trash=input("enter waste name:-")
waste=list(df["waste"])
bin=list(df['bin_colour'])
for i in waste:
    if trash==i:
        x=waste.index(i)
        print(bin[x])