month = {
    "January": 31,
    "February": 28,
    "March": 31,
    "April": 30,
    "May": 31,
    "June": 30,
    "July": 31,
    "August": 31,
    "September": 30,
    "October": 31,
    "November": 30,
    "December": 31
}
user = input("Enter the month: ").capitalize()
if user in month:
    if user == "February":
        yn = input("Is it a leap year? (yes or no): ").strip()
        if yn == "yes":
            print("February has 29 days.")
        else:
            print("February has 28 days.")
    else:
        print(f'{user} has {month[user]} days.')
else:
    print("Invalid month.")