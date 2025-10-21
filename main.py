
#1.LAMBDA PROGRAM DICTIONARY
people_list = [{'name': 'Ashika', 'age': 32},
                 {'name': 'Prakalya', 'age': 3},
                 {'name': 'Rajavelu', 'age': 35},
                 {'name': 'Arjun', 'age': 15},
                 {'name': 'Raj', 'age': 75},
               {'name': 'Rani', 'age': 18}]
new_list = []
#using lambda function to filter the people age above 18 and each time value is assigned to n from people_list(n for n in people_list)
filtered = [n for n in people_list if n['age'] >= 18]
new_list.append(filtered)

print("Please find the new list of People:",new_list)


#2.REDUCE FUNCTION AND LAMBDA EXPRESSION
from functools import reduce
#given list of values
number_list = [10,6,100,2]

#reduce() function applies specific function cumulatively to items of an iterator, reducing it to a single value
#lambda function takes two arguments and returns their product
product_value = reduce(lambda x, y: x * y, number_list)

print("Please find the Product value:", product_value)

#3.LIST COMPREHENSION
given_list = [1, 2, 3, 4, 5]

#using lambda function checking whether square of value is even
is_even = lambda n: n % 2 == 0
#using list comprehension to crearte a square of even numbers
squares_of_values = [n**2 for n in given_list if is_even(n)]

print("Please find the square of values:",squares_of_values)

#4.LAMBDA FUNCTION TO CHECK GIVEN STRING IS NUMBER
input_value = input("Enter a Value:")
#lambda function to check the value is number is_num returns true or false value
is_num = lambda n: n.replace('.', '', 1).isdigit()

if is_num(input_value):
    print("The Entered string is numeric",input_value)
else:
    print("The Entered value is not numeric")


#5.LAMBDA FUNCTION TO EXTRACT YEAR MONTH AND DAY
import datetime
#get the current date and time using 'datetime.datetime.now()' and store it in today_datetime
today_datetime = datetime.datetime.now()

#lambda function to extract year value from datetime object 'dt'
year = lambda dt: dt.year
#lambda function to extract month value from datetime object 'dt'
month = lambda dt: dt.month
#lambda function to extract day value from datetime object 'dt'
day = lambda dt: dt.day

print("Current Date and Time:", today_datetime)
print("Year:",year(today_datetime))
print("Month:", month(today_datetime))
print("Day:",day(today_datetime))


#6.FIBONACCI SERIES WITH LAMBDA FUNCTION
#import the reduce function from functools module
from functools import reduce

#lambda function 'fibonacci' generates fibonacci series up to n elements
#reduce function along with lambda function to initiate list [0,1] to generate fibonacci series
fibonacci = lambda n: reduce(lambda x, _: x+[x[-1]+x[-2]],range(n-2), [0, 1])
#getting input from user
input_value = input("Enter the Fibonacci series number : ")

if input_value.isdigit():
    print("fibonacci values for the entered digit")
    print(fibonacci(int(input_value)))
else:
    print("kindly enter a valid number")




