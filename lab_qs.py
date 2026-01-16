#1
import calendar

year = int(input("Enter the year: "))
month = int(input("Enter the month: "))
day = int(input("Enter the day: "))

month_name = calendar.month_name[month]
print(f"The date is: {month_name} {day}, {year}")


#2
name = input("Enter your first name: ")
age = int(input("Enter your age: "))

print(f"Nice to meet you, {name}. You're {age} years young!")


#3
first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")

print(f"Goodbye, {first_name} {last_name}. Have a great day!")


#4
first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")

print(f"Hello, {first_name} {last_name}! Nice to meet you.")


#5
color = input("Enter a color: ")
animal = input("Enter an animal: ")

print(f"You chose a {color} {animal}.")


#6
food = input("Enter a food: ")
drink = input("Enter a drink: ")

print(f"Your order is: {food} with a {drink}.")


#7
color = input("Enter your favorite color: ")
food = input("Enter your favorite food: ")

print(f"Oh wow, {color} is such a lovely shade, and {food} sounds absolutely delicious!")


#8
city = input("Enter a city: ")
state = input("Enter a state: ")

print(f"You are in {city}, {state}.")


#9
x = 3
y = 7

temp = x
x = y
y = temp

print("x =", x)
print("y =", y)