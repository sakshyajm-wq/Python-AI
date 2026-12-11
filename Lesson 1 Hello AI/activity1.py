print("Hello i am an AI bot its nice to meet you!")
name = input("What is your name?")
print(f"Its nice to meet you {name}")
print("How are you feeling today (good/bad) ?")
mood = input().lower()
if mood == "good":
    print("Im glad to hear that!")
elif mood == "bad":
    print("Im sorry to hear that. hope things get better soon!")
else:
    print("Sometimes it is hard to put feelings into words.")
print(f"it was nice chatting with you {name}. Goodbye!")