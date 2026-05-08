import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
points=0
def waste_seg():
    
    df=pd.read_csv('waste.csv',names=['waste','bin_colour'])
    trash=input("enter waste name:-")
    waste=list(df["waste"])
    bin=list(df['bin_colour'])
    for i in waste:
        if trash==i:
            x=waste.index(i)
            print(f"the bin to uses is={bin[x]}")

def quiz():
    global points
    df1=pd.read_csv("quiz.csv",names=["question","answer"])
    question=list(df1["question"])
    answer=list(df1["answer"])
    q=0
    n=5
    marks=0
    while n>0:
        for i in question:
            q+=1
            print(f"{q}: {i}")
            ans_gave=input("enter answer:-").upper()
            x=question.index(i)
            if ans_gave==answer[x]:
                print("correct answer!!!!🥳🥳")
                n-=1
                marks+=1
                print(f"marks={marks}")
            else:
                print('wrong answer')
                n-=1
                print(f"marks={marks}")
    if marks>4:
        points+=1 

def energy():
    global points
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
    if total_energy==18:
        points+=1
    x=np.array(list(d.keys()))
    y=np.array(list(d.values()))
    plt.title("energy you use")
    plt.plot(x,y)
    plt.xlabel("APPLIANCE")
    plt.ylabel("KW ENERGY") 
    plt.show()
    plt.grid()
    plt.legend()  

def water_conserve():
    global points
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
            points-=1
            print("points deducted")
        elif water_used_during_activity<d[activity_performed]:
            print('very nice ! \n '
                  'you are going good on saving our planet')
            points+=1
        else:
            print('good work! , you can still save more water!') 
            points+=1   
    x=np.array(used_water)
    y=np.array(activity)
    plt.title("water you should use")
    plt.plot(x,y)
    plt.xlabel("used water")
    plt.ylabel("activity") 
    plt.show()
    plt.grid()
    plt.legend()  
    
def carbon_footprint():
    global points
    df=pd.read_csv('carbon.csv',names=['car name','engine','emissions'])
    engine_type=list(df["engine"])
    emissions=list(df["emissions"])
    d=dict(zip(engine_type,emissions))
    n=input("enter your vehicle engine type").upper()
    print(f"the emission level of you vehical is {d[n]}")
    if d[n]=="HIGH EMMISSION" or d[n]=="VERY HIGH EMMISSION":
        print("use BS6 or BS6 ph2 vehicle")
        point-=1
        print("point dedcuted")
    else:
        points+=1  

while True:
    print('\n \n 1=waste segregation \n'
          '2=recycling awareness quiz \n'
          '3=energy usage tracker \n'
          '4=water conservation monitor \n'
          '5=carbon footprint claculator \n'
          '6=points and exit\n'
          'THESE ARE YOUR CHOICES \n')
    print("#-------------------------------------------------------------------------------#")
    choice=int(input("hi master welcome to your sustainable living solution menu \n"
                    "today is friday and temparature is 31C☀️\n" 
                   "HOW CAN I HELP YOU TODAY CHOICE OPTION FROM ABOVE MENU:- \n"))
    print("#-------------------------------------------------------------------------------#") 
    if choice==1:
        waste_seg()
    elif choice==2:
        quiz()
    elif choice==3:
        energy()
    elif choice==4:
        water_conserve()
    elif choice==5:
        carbon_footprint()
    else:
        print(f'your points are {points}')
        if points>2:
            print('you get CHAT GPT FREE for 1 year since you worked for sustainable life 🥳🥳')
        else:
            print('you are harming the world please work on it')
        break
    
    