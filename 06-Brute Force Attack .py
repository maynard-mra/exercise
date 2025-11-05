correctpassword = "12345"
attempts = 5

while attempts > 0:
    password = input("Enter your password: ")

    if password == correctpassword:
        print("Access granted.")
        break
    else:
        attempts -= 1
        if attempts > 0:
            print(f"Incorrect password. {attempts} attempts remaining.")
        else:
            print("Maximum attempts reached.")