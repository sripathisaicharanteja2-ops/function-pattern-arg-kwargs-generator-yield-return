#generators
'''#no tuple comprehension in above cases if we remove those braces and
keep paranthesiss then outcome is generator '''
'''a=[i for i in range(16)]
print(a)
print(type(a))'''

'''a=(i for i in range(16))
print(*a)
print(type(a))'''

'''a=(i for i in range(16))
#print(list(a))
#print(tuple(a))
print(set(a))'''

'''#a generator is also a function which can be used as iterator(loop) by
producing
group of values where we are using yield keyword'''

'''#yield vs return
#return =return will terminate function where as yield can pass the function and
go on with every successive iteration'''

'''a,b=[int(x) for x in input("Enter the values").split(",")]
def check(a,b):
    while a<b:
        a=a+1
        #return a
    return a
print(check(a,b))'''

'''a,b=[int(x) for x in input("Enter the values").split(",")]
def check(a,b):
    while a<b:
        a=a+1
        yeild a
print(*check(a,b))'''

#yield vs return

'''def mygen():
    return "python"
    return  "java"
    return "dsa"
    return "python","java","dsa"
print(mygen()) '''

'''def mygen():
    return "vja"
    return  "vzg"
    return "hyderabad"
print(*mygen())'''


'''#next()
d=mygen()
print(next(d))
print(next(d))
print(next(d))
print(next(d)) #error in this line '''


'''#max()
print(max(4,5,6,7,8,9,10,20))
#min()
print(min(4,5,6,7,8,9,10,20))
#sum()
a=4,5,6,7,8,9,10,20
print(sum(a))'''



'''#build -in function
print(dir())
print(dir("__builtins__"))'''


'''#fromkeys()
a="codegnan"
print(a)
print(str(a))
print(list(a))
print(tuple(a))
print(set(a))
#print(dict(a))

b=dict.fromkeys(a)
print(b)'''



'''#eval()
a="codegnan"

b=dict.fromkeys(a,"pooja")
print(b)
b["o"]="python"
print(b)  '''

#eval()
'''
while True:
    a=int(input("a value"))
    b=int(input("b value"))
    print(a+b)'''
'''
while True:
    a=int(input("a value"))
    b=int(input("b value"))
    print(a+b)'''
'''while True:
    a=eval(input("a value"))
    b=eval(input("b value"))
    print(a+b)'''


#zip()-> we can combine multiple collection into one collections into one collection
'''a=[10,20,30,40,50]
names=["sejal","pavani","vineela","pooja","mounika"]
print(a+names)

'''b=zip(a,names)
print(b)'''

b=list(zip(a,names))
print(b)

b=tuple(zip(a,names))
print(b)

b=set(zip(a,names))
print(b)

b=dict(zip(a,names))
print(b)'''s













