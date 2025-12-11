age = int(input("Enter your age: "))

if age > 3:
    if age < 18:
        print(f"Your age is {age} and you are allowed to go to school")
    else:
        print(f"Your age is {age} and you can't go to school")
else:
    print(f"Your age is {age} and you are not allowed to go to school")