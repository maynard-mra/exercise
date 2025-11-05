details = {
    "name": input("Enter your name: "),
    "place": input("Enter your place of birth: ")
}
while True:
    try:
        age = int(input("Enter your age: "))
        details["age"] = age
        break
    except ValueError:
        print("Enter a valid number: ")
print(details)