import random
flag = "yes"

while flag == "yes":
    number = int(input("enter a number between 1 and 10: "))
    random_number = random.randint(1, 10)
    if number == random_number:
        print(f"you won a price, the random number was {random_number}")
    else:
        print(f"sorry do didn't guess the random number {random_number}  ")

    flag = input("do you want to guess another number (yes/no): ")

print("thanks for playing with us!!")