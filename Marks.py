# student_marks=[85,90,75,90,60]
# print('total_marks:-',sum(student_marks))
# print('hightest_marks:-',max(student_marks))
# print('lowest_marks:-',min(student_marks))
# print('average_marks:-',sum(student_marks)/len(student_marks))

# Write a lambda function to calculate the square of a number.\
square=lambda a:a*a
print(square(5))

# Question: Write a lambda function to add two numbers.
add=lambda a,b:a+b
print(add(10,30))

add=lambda x,y=5:x+y
print(add(10))
print(add(10,20))