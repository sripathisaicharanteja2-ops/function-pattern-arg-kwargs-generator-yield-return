#* arguments-> * is used to unpack the elements
'''a=[4,5,6,7,8,9]
print(a)
print(*a)'''

'''a=(4,5,6,7,8,9)
print(a)
print(*a)'''

'''a={4,5,6,7,8,9}
print(a)
print(*a)'''

'''a={"name":"pooja","year":2026}
print(a)
print(*a)'''

'''a,b,c=2,3,4
print(a)
print(b)
print(c)'''

'''a,b,c=2,3,4,5,6,7,8,9,10
print(a)
print(b)
print(c)''' #error

'''a,b,c=2,3,4,5,6,7,8,9,10
print(*a)
print(b)
print(c)'''

'''a,b,c=2,3,4,5,6,7,8,9,10
print(a)
print(*b)
print(c)'''

'''a,b,c="codegnan"
print(a)
print(b)
print(c)'''#error

'''a,b,c="cod"
print(a)
print(b)
print(c)'''

'''a,*b,c="codegnan"
print(a)
print(*b)
print(c)'''

'''#variable length arguments automatically stores in
tuple and we use star argument'''

#variable length arguments
'''
def check(*a):
    print(a)
    print(type(a))
check()
check(2,3,4,5,6,7,8)
b=[3,4,5,6,7]
check(*b)
c={8,9,10}
check(*c)
d={"year":2026,"month":5}
check(*d)'''


'''def check1(*a):
    d=1#creating variable
    print(a)
    print(type(a))
    for i in a:
        if type(i) in (int,float):
            d=d+i
            print(d)
check1()
check1(2,3,4,5)
check1(2,4,5.3,2.3)
check1(1,3,4,5,2.3,4.5,"pooja")'''


#kwargs(**)
'''def check2(**a):
    print(a)
    print(type(a))
    for i in a:
        print(i)
    for i in a.keys():
        print(i)
    for i in a:
        print(a[i])
    for i in a.values():
        print(i)
    for i in a:
        print(i,a[i])
    for i in a.items():
        print(i)
check2()
details={"names":["charan","vignesh","aditya"],"status":["p","a","p"]}
check2(**details)'''


'''#both * and ** usage
def final(*a,**b):
    d=2#creating a variable
    print(a)
    print(b)
    print(type(a))
    print(type(b))
    for i in a:
        if type(i) in (int,float):
            d=d+i
            print(d)
    for i,j in b.items():
        print("key is ",i)
        print("value is",j)
final()
data=(2,4,4.5,2.3,"python",5+9j,True,False)
final(*data)
details={"names":["charan","vignesh","aditya"],"status":["p","a","p"]}
final(**details)
final(*data,**details)'''


#marks anyalsis report:
'''n=int(input("Enter the no of students"))
marks=[]
sum=0
for i in range(1,n+1):
    marks1=int(input(f"Enter marks of student{i}"))
    marks.append(marks1)
    sum=sum+marks1
print(marks)
for i in marks:
     print(i)
print("minimum marks",min(marks))
print("maximum marks",max(marks))
print("total",sum)
print("average",sum/n)
print("total students=",n)     '''


#This is new
'''a=[7,8,9]
temp=a[1]
for i in a:
    if temp>i:
        temp=i
print("least element=",temp)'''

'''a=[7,8,3,2,1]
temp=a[0]
for i in a:
    if i>temp:
        temp=i
print("highest element=",temp)'''

    
    



