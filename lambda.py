# Write a lambda function to calculate the square of a number.\
# square=lambda a:a*a
# print(square(5))
from functools import reduce

# Question: Write a lambda function to add two numbers.
# add=lambda a,b:a+b
# print(add(10,30))

# add=lambda x,y=5:x+y
# print(add(10))
# print(add(10,20))

# Write a lambda function to multiply any number of values.
multiply=lambda *args:reduce(lambda x,y:x*y,args)
print(multiply(10,2))
print(multiply(10,20,30))
print(multiply(10,20,30,40))


