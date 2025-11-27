#Changing Elements
numbers = [10,20,30,40]
numbers[2] = 100
print(numbers)

#Adding Elements

#Append(adds to the end)
numbers.append(50)

#Insert (adds at a specific position)
numbers.insert(1,15)

#Extend (adss multiple elements)
numbers.extend([60,70,80])

print(numbers)

#Removing Elements

numbers.remove(100)
numbers.pop(2)
numbers.pop()
del numbers[1]
numbers.clear()
