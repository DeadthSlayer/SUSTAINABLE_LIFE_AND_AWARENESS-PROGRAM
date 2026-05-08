import pandas as pd
df=pd.read_csv('carbon.csv',names=['car name','engine','emissions'])
engine_type=list(df["engine"])
emissions=list(df["emissions"])
d=dict(zip(engine_type,emissions))
n=input("enter your vehicle engine type").upper()
print(f"the emission level of you vehical is {d[n]}")
if d[n]=="HIGH EMMISSION" or d[n]=="VERY HIGH EMMISSION":
    print("use BS6 or BS6 ph2 vehicle")  