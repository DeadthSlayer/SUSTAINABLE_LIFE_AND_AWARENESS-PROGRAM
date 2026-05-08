import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
no_app=int(input("no of appliance:-"))
d={}
total_energy=0
for i in range(no_app):
    app=input("enter the appliance used:")
    watt=int(input("enter rating in kwh:-"))
    d[app]=watt
    
no_app_used=int(input(" no of appliance used in a day"))
for i in range(no_app_used):
    app_used=input("appliance used one at a time:-")
    app_used_time=int(input(f"enter time {app_used}:-"))
    total_energy+=d[app_used]*app_used_time
total_bill=total_energy*8
print(f"total energy used={total_energy}")
print(f"total bill for the day at 8rs/unit={total_bill}")

x=np.array(list(d.keys()))
y=np.array(list(d.values()))
plt.title("energy you use")
plt.plot(x,y)
plt.xlabel("APPLIANCE")
plt.ylabel("KW ENERGY") 
plt.show()
plt.grid()
plt.legend()  
