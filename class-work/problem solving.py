'''
a,b,c= tuple(map(int,input().split()))

if a==b and a==c and b==c:
                 print("Equ")
elif a!=b and b!=c and a!=c:
    print("Sca")
else:
    print("Iso")




ch= input()

vol='aeiouAEIOU'

if ch in vol:
    print("Vol")
elif ch.isalpha():
    print("Con")
elif ch.isdigit():
    print("Dig")
else:
    print("Spcl")


units=int(input())
charge=0

if units<=100:
    charge=units*1
elif 100>units<=200:
    charge=100+(units-100)*2
else:
    charge=300+(units-200)*3

print(charge) 


num=input()
res=0
l=len(num)

for i in num:
    res+=int(i)**1
    
if res==num:
    print("Arm")
else:
    print("Not Arm")
    

age=int(input())
price=200
fare=0
if age<5:
    fare=0
if 5<=age<=18:
    fare= price - price*0.5
elif age>60:
    fare= price - price*0.3
else:
    fare=price

print(fare)


for i in range(1,10):
    if i==15:
        break
    print(i)
else:
    print("End of nums")
    

products=['laptop','mouse','keypad','speaker','watch']
search=input("Enter the product: ").strip()

for i in products:
    if i==search:
        print("Product found! Shop now")
        break
    print(i)
else:
    print("End of the products.The item you search for is not found")
    

i=0

while i<5:
    if i==13:
        break
    print(i)
    i+=1
else:
    print("End of nums")
    
#30
num=input("Enter the mobile number")

if len(num)==10:
    if num.isdigit():
        sts='6789'
        if num[0] in sts:
            print("Valid Number")
        else:
            print("Number needs to starts with 6-9")

    else:
        print("Enter the digits properly [0-9]")
else:
    print("Length needs to 10")
    
#29
a,b,c=tuple(map(int,input("Enter the marks:").split()))

if a<=b<=c:
    print("increasing")

elif a>=b>=c:
    print("decreasing")

else:
    print("fluctuating")
    

#27
data={
    1:'Mon - WD',
    2:'Tue - WD',
    3:'Wed - WD',
    4:'Thr - WD',
    5:'Fri - WD',
    6:'Sat - WE',
    7:'Sun - WE',
    }

num = int(input("Enter the num: "))
print(data[num])


#27
num=input()

if len(set(num))==len(num):
    print("uni")
else:
    print("dup")
    


num=input()
s=set()

for i in num:
    if i not in s:
        s.add(i)
    else:
        print(i)
        
num=input()

print(len(num)-len(set(num)))


#23
hrs,mins=tuple(map(int,input("Enter the time (HH:MM): ").split(':')))

if 0<=hrs<24 and 0<=mins<60:
    print("Valid Time")
else:
    print("Invalid Time")


#19
number= input("Enter the number: ")
n=len(number)

if n%2==0:
    l=list(map(int,number))
    if sum(l[:n//2])==sum(l[n//2:]):
        print("lucky number")
    else:
        print("unlucky number")
   

else:
    print("Unlucky number")
    
'''


        

          


    
    















