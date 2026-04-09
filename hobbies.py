hobbies= ['coding', 'cooking', 'music']

print(f"First: {hobbies[0]}")
print(f"Last: {hobbies[-1]}")

hobbies.append('boxing')

print(f"I have {len(hobbies)} hobbies ")

for hobbie in hobbies:
    print(f"I enjoy: {hobbie}")


look_up_hobbie = input("Enter the hobbie you want to look up: ")

exists = look_up_hobbie in hobbies

if exists:
    print(f"✅The hobbie {look_up_hobbie} is part of the list")
else:
    print(f"❌The hobbie {look_up_hobbie} is not part of the list")