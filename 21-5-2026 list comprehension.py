"""Every list comprehension can be rewritten
as for loop but in for list cannot be possible"""
#a=["codegnan","python","course"]
'''b=str(a)
print(b)
c=b.upper()
print(c)'''
#syntax
#a=[exp for var in collection/range]

'''b=[i.upper() for i in a]
print(b)'''

'''a=["vja","hyd","vzg"]
b=[i.title() for i in a]
print(b)'''
'''a=[2,4,6,7,8,12,13]
b=[i*i for i in a]
print(b)'''
#if-usage in list comprehension
'''a=[i for i in range(16)]
print(a)'''
'''a=[ i for i in range(16) if i%2==0 ]
print(a)'''
'''fruits=["apple","grapes","mango","kiwi","dragon","berry"]
b=[i for i in  fruits if "a" in i]
print(b)'''



'''fruits=["apple","grapes","mango","kiwi","dragon","berry"]
b=[i for i in  fruits if "a" not in i]
print(b)'''
#no- elif usage in list comprehension


'''#if-else usange in list comprehension
a=[i**2 if i%2==0 else i*5 for i in range(21)]
print(a)'''

'''a=[1,2,3,4,5]
b=[5,4,3,2,1]
c=[a[i]+b[i] for i in range(len(a))]
print(c)'''

