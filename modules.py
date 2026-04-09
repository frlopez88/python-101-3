from math import sqrt, ceil, floor, pow
import json 
import random

#square root
num1 = 16 
num2 = sqrt(num1)
print(f"square root of {num1} = {num2}")

#round a number to the top 
num3 = 7.12
num4 = ceil(num3)
#round a number top the bottom
num5 = floor(num3)
print(f"cliel ({num3})= {num4} - floor({num3})={num5}")

#power 
num6 = 4 
num7 = pow(num6,2)
num8 = pow(num6,3)
num9 = pow(num6,4)

print(f"{num6} power of 2 = {num7}")
print(f"{num6} power of 3 = {num8}")
print(f"{num6} power of 4 = {num9}")


obj1 = { "name" : "Fernando" , "age" : 37 }

obj_cast_to_string = json.dumps(obj1)

print(obj1)
print(obj_cast_to_string.upper())


random_number = random.randint(1, 10)
print(random_number)
