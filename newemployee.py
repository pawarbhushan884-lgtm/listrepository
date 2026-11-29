# Write a Python program to count even and odd numbers in a list.

numbers=[10,15,20,25,30,35,40,45,50]
even_count=0
odd_count=0
for number in numbers:
    if number % 2 == 0:
        even_count += 1
        print('even_number',number)
    else:
        print('odd_number',number)
        odd_count += 1
print('total even_count:',even_count)
print('totl odd_count:',odd_count)

