amount=int(input("enter the amount"))
actual_amount=amount
if amount>10000:
    actual_amount=amount- amount*0.5
elif 8000<=amount<10000:
    actual_amount=amount- amount*0.3
elif 5000<=amount<8000:
    actual_amount=amount- amount*0.2
print(f"Amount: {amount}\n after discount:{actual_amount}")




budget=int(input("Enter the budget:"))
if budget > 20000:
    print("TRip to Goa")

elif 15000 <= budget < 20000:
    print("Go for shopping")

elif 10000 <= budget < 15000:
    print("Clubbing")

elif 5000 <= budget < 10000:
    print("GO for Cafe")

elif 2000 <= budget < 5000:
    print("GO for Movie")

elif 1000 <= budget < 2000:
    print("GO to Temple")

elif 500 <= budget < 1000:
    print("GO for Nails")

elif 100 <= budget < 500:
    print("GO for Biryani")

elif 50 <= budget < 100:
    print("Have Tea")

else:
    print("go for sleep")



products=['laptop','mouse','phone','keyboard','charger','speaker']
stocks=[100,20,500,0,200,6]

print("*"*30)
print(products)
print("*"*30)

network=True

if network:
    product=input("Enter the product : ").strip()
    if product in products:
        index = products.index(product)
        if stocks[index]==0:
            print(f'{product}- Out of stock')
        elif 1<=stocks[index]<=10:
            print(f'{product}- only few items left.Hurry up')
        else:
            print(f'{product}')
             

    else:
         print("product not found")

else:
    print("Checkout the internet")




data={
    'ajay':{'python':99,'mysql':88,'flask':90},
    'krishna':{'python':29,'mysql':100,'flask':50},
    'ruchitha':{'python':98,'mysql':96,'flask':99},
    'nishitha':{'python':85,'mysql':86,'flask':87},
    'praneetha':{'python':50,'mysql':70,'flask':60},
    'satish':{'python':10,'mysql':20,'flask':30}
    }

user=input("Enter the user: ")
avg=(data[user]['python']+data[user]['mysql']+data[user]['flask'])

if 80<=avg<=100:
    print(f'{user} got "A" grade.\nKeep it up')
elif 60<=avg<=80:
    print(f'{user} got "B" grade.\nGood,need to improve')
elif 40<=avg<=60:
    print(f'{user} got "C" grade.\nAverage, practice well for the next exam')
else avg<40
    print(f'{user} got Failed!!\nBring your parents')    
    
           
    
    
    
    
    
        
        
        
        
        
        
        
    
                   
    
