#application  on python BMI
'''while True:
    weight=float(input("Enter the weight in kg"))
    height=float(input("Enter the height in m"))
    bmi=weight/(height)**2
    print(f"body mass index={bmi}")
    if bmi==18.5:
       print("Healthyweight")
    elif 18.5<bmi<=24.5:
        print("NORMAL WEIGHT")
    elif 24.5<bmi<=29.5:
        print("Over weight")
    elif bmi>=30:
        print("obesity")'''
#RAILWAY TICKET
'''ticket_price=1000
while True:
    gender=input("Enter gender male/female")
    age=int(input("Enter the age"))
    if gender=="male":
        if age>=60:
            print("Person gets 30 percent discount")
            print("Price of ticket=",0.7*ticket_price)
        else:
            print("Person gets no discount")
            print("Price of ticket=",ticket_price)
    elif gender=="female":
        if age>=60:
            print("woman gets 50 percent discount")
            print("Price of ticket=",0.5*ticket_price)
        else:
            print("woman gets 30 percent discount")
            print("Price of ticket=",0.7*ticket_price)
            break'''
#ATTENDANCE REPORT
'''n=int(input("Enter the number of students"))
p=0
a=0
for i in range(1,n+1):
    print(f"Enter the attendance of student{i}")
    attendance=input("present/absent")
    if attendance=="present":
        p=p+1
    elif attendance=="absent":
        a=a+1
print(f"present={p}")
print(f"absent={a}")'''






