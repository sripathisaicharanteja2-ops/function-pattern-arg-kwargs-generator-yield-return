'''n=int(input("Enter rows"))
for i in range(n):
    print("*"*(n-i))'''
'''#right angled traingle
n=int(input("Enter the number of rows"))
for i in range(1,n+1):
    print("*"*i)'''
'''#pyramid
n=int(input("Enter rows"))
for i in range(1,n+1):
    print(" "*(n-i)+"* "*i)'''
#Reverse pyramid
'''n=int(input("Enter rows"))
for i in range(n):
    print(" "*i+"* "*(n-i))'''
#calculate
'''a=10
b=20
print("sum=",a+b)
print("diff=",a-b)
print("product=",a*b)
a=100
b=200
print("sum=",a+b)
print("diff=",a-b)
print("product=",a*b)
a=100
b=200
print("sum=",a+b)
print("diff=",a-b)
print("product=",a*b)'''

#using functions
'''def calculate(a,b):
    print("the sum is",a+b)
    print("the diff is",a-b)
    print("the product is",a*b)
calculate(23,35)
calculate(10,20)
calculate(100,200)
calculate(1000,2000)'''

'''#integer division,power,modules
def calculate(a,b):
    print("the division is",a//b)
    print("the power is",a**b)
    print("the modules is",a%b)
calculate(5,6)
calculate(2,3)
calculate(3,2)
calculate(1,2)'''

'''def add():
    a=int(input("a value"))
    b=int(input("b value"))
    print(a+b)
add()'''

'''def add(a,b):
    print(a+b)
add(4,5)'''

'''while True:
    def calculate():
        a=int(input("Enter the a value"))
        b=int(input("Enter the b value"))
        option=int(input("choose the option"))
        if option==1:
            print(a+b)
        elif option==2:
            print(a-b)
        elif option==3:
            print(a*b)
        else:
            print("Invalid")
    calculate()'''
 #another method                           
'''def cal(n):
    if  n==1:
        print(a+b)
    elif n==2:
        print(a-b)
    elif n==3:
        print(a*b)
    else:
        print("Invalid")
n=int(input("Enter the option\n 1. add \n 2.subtract \n 3.multiply\n"))
a=int(input("Enter a value"))
b=int(input("Enter b value"))
cal(n)'''
#another method
'''def add():
    print(a+b)
def sub():
    print(a-b)
def mult():
    print(a*b)
while True:
    a=int(input())
    b=int(input())
    option=int(input("choose the option 1 add 2 subtract 3 multiply")
    if option==1:
        add()
    elif option==2:
        sub()
    elif option==3:
        mult()
    else:
        print("Invalid")'''
#center pyramid
'''n=int(input("Enter number of rows"))
for i in range(1,n+1,2):
    print(" "*(n-i),"* "*i)'''
#Reverse  center pyramid
'''n=int(input("Enter number of rows"))
for i in range(n,0,-2):
    print(" "*(n-i),"* "*i)'''
'''#Diamond Pattern
    *
   ***
  *****
   ***
    *    '''
'''n=int(input("Enter no of rows"))
for i in range(1,n+1,2):
    print(""*((n-i)//2)," * "*i)
for i in range(n-2,0,-2):
    print(""*((n-i)//2)," * "*i)'''

'''n = int(input("Enter no of rows"))
for i in list(range(1, n+1, 2)) + list(range(n-2, 0, -2)):
    print(" " * (n-i) + "* " * i)'''
#next one
'''Butterfly Pattern

Output:

*      *
**    **
***  ***
********
***  ***
**    **
*      * '''

'''n=int(input("Enter no of rows"))
for i in list(range(1,n+1))+list(range(n-1,0,-1)):
    print("*"*i+" " * (2*(n-i))+"*"*i)'''

#hollow pyramid
'''Hollow Pyramid Pattern

Output:

    *
   * *
  *   *
 *     *
*********       '''

'''for i in range(5):
    for j in range(9):
        if i+j==4 or j-i==4 or i==4:
            print("*",end="")
        else:
            print(" ",end="")
    print()'''


'''#reverse hollow pyramid
for i in range(5):
    for j in range(9):
        if i==0 or i==j or i+j==8:
            print("*",end="")
        else:
            print(" ",end="")
    print()'''

'''
X Pattern

Output:

*       *
 *     *
  *   *
   * *
    *
   * *
  *   *
 *     *
*       * '''
'''for i in range(9):
    for j in range(9):
        if i==j or i+j==8:
            print("*",end="")
        else:
            print(" ",end="")
    print()'''

'''Hollow Diamond Pattern

Output:

    *
   * *
  *   *
 *     *
  *   *
   * *
    *        '''
'''for i in range(7):
    for j in range(7):
        if i+j==3 or j-i==3 or i+j==9 or i-j==3:
            print("*",end="")
        else:
            print(" ",end="")
    print()'''



'''Butterfly Hollow Pattern

Output:

*      *
**    **
* *  * *
*  **  *
*  **  *
* *  * *
**    **
*      *                      '''

'''for i in range(8):
    for j in range(8):
        if i==j or j==7 or j==0 or i+j==7:
            print("*",end="")
        else:
            print(" ",end="")
    print()'''

'''
*********
*       *
* ***** *
* *   * *
* * * * *
* *   * *
* ***** *
*       *
*********                  '''







'''  
Hourglass Pattern

Output:

*********
 *******
  *****
   ***
    *
   ***
  *****
 *******
*********                '''

for i in range(9):
    for j in range(9):
        if i==j or i+j==8 or i==8 or i==0:
            print("*",end="")
        else:
            print(" ",end="")
    print()
    










