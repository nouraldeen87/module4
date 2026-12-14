#!/usr/bin/python3
first_number=int(input("Give me the first number: "))
second_number=int(input("Give me the second number: "))
total_p= first_number + second_number
total_n= first_number - second_number
total_m= first_number * second_number
total_d= first_number // second_number
print("Thank you!")
print(f"{first_number} + {second_number} = {total_p}")
print(f"{first_number} - {second_number} = {total_n}")
print(f"{first_number} / {second_number} = {total_d}")
print(f"{first_number} * {second_number} = {total_m}")
