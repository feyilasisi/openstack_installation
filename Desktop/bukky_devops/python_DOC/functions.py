# write a function that finds the mean of a list of numbers



# make this function more modular
# function 1 = will sum the numbers
# function 2 = will find the mean of the sum

# sum of numbers
def sum_of_numbers(num1, num2):
    sum = num1 + num2
    return sum
    

def mean(sum_of_numbers):
    # mean of numbers
    mean_of_sum = sum_of_numbers / 2
    return mean_of_sum

# 10, 30
sum_of_num = sum_of_numbers(10, 30)
mean_of_sum = mean(sum_of_num)
# print(f"The mean of the numbers is: {mean_of_sum}")


def no_parm():
    greetings = "Hello, my name is Feyisayo Lasisi."
    return greetings

greet = no_parm()
# print(greet)

# write a function that take in parameters of name and age and
# returns a string that says "Hello, my name is [name] and I am [age] years old."
# call the function with your name and age and print the result

def greet(name, age):
    greeting = f"Hello, my name is {name}, and I am {age} years old."
    return greeting

feyi_greeting = greet("Feyisayo Lasisi", 25)
# print(feyi_greeting)

tobi_greeting = greet("Tobi Animasaun", 35)
# print(tobi_greeting)

doc_greeting = greet("Doc", 15)
# print(doc_greeting)

# write a function that that prints if a number is even or odd based 
# on the number passed as a parameter

def even_or_odd(number):
    # check if the number is even or odd
    if number % 2 == 0:
        return f"{number} is Even."
    else:
        return f"{number} is Odd."

is_even_or_odd = even_or_odd(11)
# print(is_even_or_odd)
is_even_or_odd_2 = even_or_odd(18)
# print(is_even_or_odd_2)

# Exercise 2
# two arguments, a and b.
# return the greater of the two numbers.
def find_max(a, b):
    if a > b: #false
        return f"{a} is greater than {b}"
    elif a == b: #false
        return f"{a} and {b} are equal"
    else:
        return f"{b} is greater than {a}"

max = find_max(15, 150)
# print(max)

# Simple Calculator
# Task:
# Write a function calculator(a, b, operation) that:
# Adds if operation is "+"
# Subtracts if "-"
# Multiplies if "*"
# Divides if "/"

def calculator(a, b, operation):
    if operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    elif operation == "*":
        return a * b
    elif operation == "/":
        return a / b
    else:
        return "Invalid operation"

result = calculator(10, 5, "*")
print(result) 