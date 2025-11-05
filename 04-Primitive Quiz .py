capitals = {
    "France": "paris",
    "Germany": "berlin",
    "Ukraine": "kyiv",
    "Russia": "moscow",
    "Italy": "rome",
    "Spain": "madrid",
    "UAE": "abu dhabi",
    "Singapore": "singapore",
    "Greece": "athens"
}

for country, capital in capitals.items():
    while True:
        answer = input(f"What is the capital of {country}? ").lower()
        if answer == capital:
            print("Correct!")
            break
        else:
            print("Try Again")
