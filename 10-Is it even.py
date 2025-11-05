def check(number):
    if number % 2 == 0:
        return f"{number} is even."
    else:
        return f"{number} is odd."

def main():
    user = int(input("Enter a number: "))
    result = check(user)
    print(result)

if __name__ == "__main__":
    main()