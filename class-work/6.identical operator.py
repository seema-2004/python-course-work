#6.Identical Operators
a=[1,2,3,4]
b=[1,2,3,4]
print('a is b:',a is b) #a is b: False
c=a
print('a is c:',a is c) #a is c: True
print('id(a):',id(a)) #id(a): 1785728064448
print('id(b):',id(b)) #id(b): 1785683963776
print('id(c):',id(c)) #id(c): 1785728064448

print('a is not b:',a is not b) #a is not b: True
print('a is not c:',a is not c) #a is not c: False

