#print vs return
'''def add(a,b):
    print(a+b)
add(2,4)'''

'''def add(a,b):
    return a+b
print(add(a,b))'''

'''def cal(a,b):
    c=a+b
    d=a-b
    e=a*b
    print(c)
    print(d)
    print(e)
cal(2,3)'''

'''def cal(a,b):
    c=a+b
    d=a-b
    e=a*b
    #return c
    #return d
    #return e
    return c,d,e
print(cal(3,7))'''


#keyword and positional argument:
'''def Details(id,name,mailid):
    id=10
    name="pooja"
    mailid="pooja@codegnan.com"
    print(id,name,mailid)
Details(id="id",name="name",mailid="mailid")'''


'''def Details(id,name,mailid):
    print(id,name,mailid)
Details(id="id",name="name",mailid="mailid")
Details(id=20,name="sophia",mailid="s@gmail.com")
Details(id=30,name="dedeepya",mailid="d@gmail.com")
Details(40,"nakshatra","n@gmail.com")
Details("Ashika","a@gmail.com",50)
Details(mailid="m@gmail.com",id=60,name="mounika")'''

#default arguments
'''def Grocery(item,price):
    print("item is %s" %item)
    print("price is %.2f" %price)
Grocery("sugar",100)'''

'''def Grocery(item="rice",price=1500):
    print("item is %s" %item)
    print("price is %.2f" %price)
Grocery()'''

'''def Grocery(item,price=200):
    print("item is %s" %item)
    print("price is %.2f" %price)
Grocery("dhal")'''

'''def Grocery(item="sugar",price):
    print("item is %s" %item)
    print("price is %.2f" %price)
Grocery(1000)'''
'''#error since becuse only first need to be empty or full
need to be filled'''

#cake,price,quantity
'''def Bakery(cakename,price,quantity):
     print("cakename is %s" %cakename)
     print("price is %.2f" %price)
     print("quantity is %d" %quantity)
Bakery("choclate",1000,2)'''

'''def Bakery(cakename="choclate",price=10000,quantity=5):
     print("cakename is %s" %cakename)
     print("price is %.2f" %price)
     print("quantity is %d" %quantity)
Bakery()'''

'''def Bakery(cakename,price=10000,quantity=5):
     print("cakename is %s" %cakename)
     print("price is %.2f" %price)
     print("quantity is %d" %quantity)
Bakery("choclate")'''

'''def splitbill():
    print("preachedbill",b/a)
a=int(input("Enter number of persons "))
b=float(input("Enter total bill"))
splitbill()'''

'''def splitbill():
    print(f"preachedbill for each person is{b/a}")
a=int(input("Enter number of persons "))
b=float(input(f"Enter total bill of {a} persons"))
splitbill()'''

'''def splitbill():
    print("preachedbill for each person is{}".format(b/a))
a=int(input("Enter number of persons "))
b=float(input("Enter total bill of {} persons".format(a)))
splitbill()'''

'''def splitbill():
    a=int(input("Enter number of persons "))
    b=float(input("Enter total bill of {} persons".format(a)))
    c=b//a
    print("preachedbill for each person is{}".format(c))
    print(f"preachedbill for each person is{c}")
splitbill()'''


    




    
    



