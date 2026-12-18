import re, random
destinations = {
    "beaches":["Bali","Maldives","Phuket"],
    "mountains":["Swiss Alps","Rocky Mountains","Himalayas"],
    "cities":["Tokyo","Paris","New York"]
}

jokes = [
    "Why dont pragrammers like nature? Too many bugs!",
    "Why did the computer go to the docter? Because it had a virus!",
    "Why do travellers always feel warm? Because of all of their hot spots!"
]

def normalize_input(text):
    return re.sub(r"\s+"," ", text.strip().lower())

def recommend():
    print("Travelbot: Beaches, Mountains or Cities?")
    preference = input("You: ")
    preference = normalize_input(preference)

    if preference in destinations:
        suggestion = random.choice(destinations[preference])
        print(f"Travelbot: How about {suggestion}?")
        print("Travelbot: Do you like it? (yes/no)")
        answer = input("You: ").lower()

        if answer == "yes":
            print(f"Travelbot: Awesome! Enjoy {suggestion}!")
        elif answer =="no":
            print("Travelbot: Lets try another")
            recommend()
        else:
            print("Travelbot: Ill suggest another")
            recommend()
    else:
        print("Sorry i dont have that type of destination")
        recommend()

def packing_tips():
    print("Travelbot: Where to?")
    location = normalize_input(input("You: "))
    print("Travelbot: How many days?")
    days = input("You: ")
    print(f"Travelbot: Packing tips for {days} days in {location}:")
    print("Pack versatile clothes")
    print("Bring chargers/adapters")
    print("Check the weather forecast")

def tell_joke():
    print(f"Travelbot: {random.choice(jokes)}")

def show_help():
    print("\nI can:")
    print("Suggest travel spots (say 'recommendation')")
    print("Offer packing tips(say 'packing')")
    print("Tell a joke (say 'joke')")
    print("Type 'exit' or 'bye' to end.\n")

def chat():
    print("Hello! Im Travelbot")
    name = input("Your name? ")
    print(f"Nice to meet you, {name}!")
    show_help()
    while True:
        user_input = input(f"{name}: ")
        user_input = normalize_input(user_input)

        if "recommend" in user_input or "suggest" in user_input:
            recommend()
        elif "pack" in user_input or "packing" in user_input:
            packing_tips()
        elif "joke" in user_input or "funny" in user_input:
            tell_joke()
        elif "exit" in user_input or "bye" in user_input:
            print("Travelbot: Safe Travels! Goodbye!")
            break
        else:
            print("Travelbot: Could you rephrase?")

if __name__ == "__main__":
    chat()