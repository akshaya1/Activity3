

import random
from colorama import Fore, Style, init

# Initialize colorama
init(autoreset=True)

def recommend():
    print(Fore.CYAN + "\nTravelBot: What type of place do you like?")
    print("1. Beaches\n2. Mountains\n3. Cities")
    choice = input(Fore.YELLOW + "Select:\n beaches for Beaches.\n 2 mountains for mountains.\n 3 cities for Cities.\n ")

    destinations = {
        "beaches": ["White Beach", "Radhanagar Beach", "Nacpan Beach", "Hawaii", "Pink Beach"],
        "mountains": ["Mount Everest", "Shimla", "Annapurna", "Mount Fuji", "Nepal"],
        "cities": ["Mumbai", "New York", "Tokyo", "Dubai", "London"]
    }

    if choice in destinations:
        dest = random.choice(destinations[choice])
        print(Fore.CYAN + f"TravelBot: Your views on visiting {dest}?")
        confirm = input(Fore.YELLOW + "You (yes/no): ").strip().lower()
        if confirm == "yes":
            print(Fore.GREEN + f"TravelBot: Great choice! Have fun in {dest}!")
        else:
            print(Fore.MAGENTA + "TravelBot: No worries! Maybe next time.")
    else:
        print(Fore.RED + "TravelBot: Sorry, I only know beaches, mountains, or cities!")

def packing_tips():
    print(Fore.CYAN + "\nTravelBot: Where are you heading?")
    place = input(Fore.YELLOW + "You: ")
    print(Fore.CYAN + "TravelBot: Travel duration?")
    days = input(Fore.YELLOW + "You: ")

    print(Fore.GREEN + f"\nTravelBot: Packing tips for your {days}-day trip to {place}:")
    tips = [
        "Pack light and comfortable clothes.",
        "Carry your charger, power bank, and adapters.",
        "Keep a small first aid kit.",
        "Don’t forget your ID and travel documents!",
        "Carry a refillable water bottle."
    ]
    for t in tips:
        print("- " + t)

def tell_joke():
    jokes = [
        "Why don’t mountains get tired? Because they peak!",
        "What did the ocean say to the beach? Nothing, it just waved!",
        "I tried to catch some fog yesterday... Mist!",
        "Why did the scarecrow win an award? Because he was outstanding in his field!"
    ]
    print(Fore.CYAN + "\nTravelBot: " + random.choice(jokes))

def show_help():
    print(Fore.GREEN + """
Here’s what I can do:
 - '1' → Suggest travel spots
 - '2' → Give packing tips
 - '3' → Tell a funny travel joke
 - '4' → Show this help message
 - '5' → End chat
""")

def chat():
    print(Fore.CYAN + "Hello! I'm TravelBot.")
    name = input(Fore.YELLOW + "Your name? ")
    print(Fore.GREEN + f"Nice to meet you, {name}!")

    show_help()

    while True:
        user_input = input(Fore.YELLOW + f"\n{name}: ").strip().lower()

        if user_input in ["exit", "bye"]:
            print(Fore.CYAN + f"TravelBot: Goodbye {name}! Safe travels!")
            break
        elif "1" in user_input:
            recommend()
        elif "2" in user_input:
            packing_tips()
        elif "3" in user_input:
            tell_joke()
        elif "help" in user_input:
            show_help()
        else:
            print(Fore.RED + "TravelBot: Sorry, I didn’t understand. Type 'help' to see options.")

# Start the chatbot
if __name__ == "__main__":
    chat()
