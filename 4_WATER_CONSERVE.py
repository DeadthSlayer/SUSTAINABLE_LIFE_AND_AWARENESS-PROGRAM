import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
df=pd.read_csv('water_save.csv',names=['activities','used_water'])
activity=list(df['activities'])
used_water=list(df['used_water'])
d=dict(zip(activity,used_water))
print(d)

no_of_activities=int(input('ENETR NO. OF ACTIVITIES WITH WATER'))
for i in range(no_of_activities):
    activity_performed=input('enter activities performed in a day one by one')
    water_used_during_activity=int(input('enter the water used in the activity'))
    if water_used_during_activity>d[activity_performed]:
         print("YOU ARE KILLING THE PALNNET !!!! \n" 
                  "YOU MOSTER!!!😈😈😈😈 \n"
                  "SAVE WATER💧💧💧") 
    elif water_used_during_activity<d[activity_performed]:
        print('very nice ! \n '
                  'you are going good on saving our planet')
    else:
        print('good work! , you can still save more water!')   
x=np.array(used_water)
y=np.array(activity)
plt.title("water you should use")
plt.plot(x,y)
plt.xlabel("used water")
plt.ylabel("activity") 
plt.show()
plt.grid()
plt.legend()  