# if {true}
  # execute code


# number = 10

# if number > 0:
#     print("The number is positive.")
# elif number == 0:
#     print("The number is zero.")
# else:
#     print("The number is negative.")


# Grading system
score = 59

if score >= 90:
    print("Grade A")
elif score >= 80:
    print("Grade B")
elif score >= 70:
    print("Grade C")
elif score >= 60:
    print("Grade D")
else:
    print("Grade F")

# Nested if statements
# age = 10
# citizen = False 

# if age >= 18:
#     if citizen:
#         print("You can vote.")
#     else:
#         print("You must be a citizen to vote.")
# else:
#     print("You are too young to vote.")



# Loops
# languages = ["Swift", "Python", "Go", "JavaScript", "Kotlin"]

# for language in languages:
#     print(language)

# fruits = ["apple", "banana", "orange", "mango", "guava"]
# for fruit in fruits:
#     print(fruit)

# While loop
# Display numbers from 1 to 5
# initialize variable
# i = 1
# n = 5

# while i <= n:
#     print(i)
#     i += 1

# for i in range(5):
#     if i == 3:
#         break  # Exit the loop when i is 3
#     print(i)

# for i in range(5):
#     if i == 3:
#         continue  # Skip the rest of the loop when i is 3
#     print(i)

# def function(num1, num2):
#     return num1 + num2

# sum_of_num = function(5, 7)
# print(sum_of_num)

# def greet(name):
#     pass

# CHALLENGES
# CHALLENGE 1:
# for number in range(1, 21):
#     if number % 2 == 0:
#         print(number, "is Even.")
#     else:
#         print(number, "is Odd.")

# CHALLENGE 3:
# total = 0
# for number in range(1, 11):
#     total += number
    
# print("The sum of numbers are:", total)

# CHALLENGE 4:
# Multiplication table of 5
# number = 5
# i = 1

# while i <= 10:
#     product = number * i
#     print(number, "x", i, "=", product)
    
#     print("variable i is now:", i)
#     i += 1
#     print("variable i is now:", i)

# CHALLENGE 5:
# numbers = [3, -1, 7, 0, -5, 8]
# positive_count = 0
# positive_sum = 0
# negative_count = 0

# for number in numbers:
#     if number > 0:
#         positive_count += 1
#         positive_sum += number

#     elif number < 0:
#         negative_count += 1
# print("The count of positive numbers are:", positive_count, "and their sum is:", positive_sum)
# print("The count of negative numbers are:", negative_count)

# CHALLENGE 6:
secret = 7

while True:
   guess = int(input("Guess the number: "))
    if guess == secret:
        print("Correct!")
        break
    elif guess < secret:
        print("The number you provided is too low. Try again.")
    elif guess > secret:
        print("The number you provided is too high. Try again.")
    else:
        print("Try again.")


# CHALLENGE 2:
# Login Simulation (3 attempts)
correct_password = "python123"
attempt_count = 0
max_attempts = 3

while attempt_count < max_attempts:
    password = input("Enter your password: ")

    if password == correct_password:
        print("Correct Password! Access Granted.")
        break
    else:
        print("Incorrect Password! Try again.")
        attempt_count += 1
        print("Attempt", attempt_count, "of", max_attempts)
if attempt_count == max_attempts:
    print("Maximum attempts reached. Access Denied.")