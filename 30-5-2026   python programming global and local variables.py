#global and local variables
'''variables inside and outside function is called global and local variables
 a variable defined above the function and is accessible to the entire global space
 is called global variable
 a variable inside the fucntion is called local variable'''
#first case of global variable
'''a=2
def check1():
    print("a value is",a)
check1()
print("a value is",a)'''


#second case of global variable
'''a=3
def check2():
    a=5
    a=a**2
    print("inside value is ",a)
check2()
print("a value is",a)'''

#thirs case of both local and global variables
'''a=4
def check3():
    a=6
    print("a value is",a)
    a=10
    print("a value is",a)
    b=12
    b+=a
    print("b value is",b)
check3()
print("a value is",a)
print("b value is",b)'''

#usage of global keyword
'''when user wants to access the global varible inside function directly and
carry forward the updated value even outside function then we need to use global key
word '''
'''a=4
def final():
    global a,b
    print("inside value is",a)
    a=15
    print("updated value is",a)
    b=20
    b=b+a
    print("b value is ",b)
final()
print("value of a is",a)
print("value of b is ",b)

#ASCII
#chr
chr(34)
chr(98)
chr(122)'''


#A-Z task
'''for i in range(65,91):
    print(chr(i),end=" ")'''


'''for i in range(97,123):
    print(f"{i}=",chr(i),end=" ")'''

a=input("Enter the name")
for i in a:
    print(f"{i}=",ord(i),end=" ")
