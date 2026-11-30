
import datetime
import time
import json


NEWS_FILE = "news.txt"
MATCHES_FILE = "matches.json"

def add_news(news_item):
    try:
        with open(NEWS_FILE, "a", encoding="utf-8") as file:
            file.write(news_item.strip() + "\n")
    except OSError as err:
        print(f"Could not save news item: {err}")


def seed_default_news():
    default_items = [
        "Liberia eFootball Gaming Day is coming soon! Get ready for an exciting event.",
        "Tickets are selling fast, get yours now!",
        "Join us for a day of football, gaming, and entertainment!",
        "Experience the thrill of eFootball in Liberia!",
        "Stay tuned for more updates and announcements!",
        "Follow us on social media for the latest news!",
        "Be part of the Liberia eFootball Gaming Day experience!",
        "Don't miss out on the action, mark your calendars!",
    ]
    for item in default_items:
        add_news(item)


def display_news():
    try:
        with open(NEWS_FILE, "r", encoding="utf-8") as file:
            lines = file.readlines()

        print("\n=== News ===")
        found = False
        for line in lines:
            cleaned = line.strip()
            if cleaned:
                print(f"- {cleaned}")
                found = True
        if not found:
            print("No news updates available yet.")
    except FileNotFoundError:
        print("No news file found yet.")
    except OSError as err:
        print(f"Could not read news: {err}")

def add_match(home, away, date):
    new_match = {"home": home, "away": away, "date": date}
    try:
        with open(MATCHES_FILE, "r", encoding="utf-8") as file:
            matches = json.load(file)
    except FileNotFoundError:
        matches = []
    except json.JSONDecodeError:
        print("Matches file is corrupted or not valid JSON.")
        return

    matches.append(new_match)

    try:
        with open(MATCHES_FILE, "w", encoding="utf-8") as file:
            json.dump(matches, file, indent=2)
        print(f"Match added: {home} vs {away} on {date}")
    except OSError as err:
        print(f"Could not save match: {err}")

def matches_update():
    fixtures = [
        {"home": "Bear Mountain", "away": "Boys Town", "date": "Saturday 10th June 2024"},
        {"home": "Lone Star", "away": "Mighty Barrolle", "date": "Sunday 11th June 2024"},
        {"home": "Nimba United", "away": "Monrovia Club Breweries", "date": "Monday 12th June 2024"},
        {"home": "FC Fassell", "away": "Deviant FC", "date": "Tuesday 13th June 2024"},
        {"home": "Invincible Eleven", "away": "Barrack Young Controllers", "date": "Wednesday 14th June 2024"},
        {"home": "Watanga FC", "away": "Liberia Shipyard FC", "date": "Thursday 15th June 2024"},
        {"home": "LPRC Oilers", "away": "Nimba United", "date": "Friday 16th June 2024"},
    ]

    try:
        with open(MATCHES_FILE, "w", encoding="utf-8") as file:
            json.dump(fixtures, file, indent=2)
        print("Matches updated successfully.")
    except OSError as err:
        print(f"Could not save matches: {err}")


def display_matches():
    try:
        with open(MATCHES_FILE, "r", encoding="utf-8") as file:
            matches = json.load(file)

        print("Upcoming Matches:")
        for match in matches:
            print(f"{match['home']} vs {match['away']} on {match['date']}")
            print("-" * 40)
    except FileNotFoundError:
        print("Matches file not found. Please update matches first.")
    except json.JSONDecodeError:
        print("Matches file is corrupted or not valid JSON.")
def OTHER():
    try:
        print("this Ticket is ocst $80 LRD")
        amount = input("How many Tcket are you Buying ")
        bill = 80 * int(amount)
        print(f"Your Bill is: {bill}")
    except ValueError:
        print("@Message >> Please enter a value Number!")

def vip():
    try:
        print("This Ticket is Cost $100 LRD")
        amount = int(input("How many are you Buying? "))
        bill = 100 * amount
        print(f"Your Bill is: {bill}")
    except ValueError:
        print("@Message >> Please enter a value Number!")

def vvip():
    try:
      print("This Ticket Cost $180 LRD")
      amount = int(input("How Many Ticket Are you Buying? "))
      bill = 180 * amount
      print(f"Your Bill is: {bill}")
    except ValueError:
        print("@Message >> Please enter a value Number!")
 
while True:
    print("======== Menue =====")
    print("Liberia eFootball Gaming Day!")
    time.sleep(2)
    option = input("1. Update Matches\n2. Display Matches\n3. Buy Ticket\n4. Exit \n5.News\nChoose an option: ")
    if option == "1":
        matches_update()
    elif option == "2":
        display_matches()
    elif option == "3":
        print("Ticket Options:")
        print("1. Other ($80 LRD)")
        print("2. VIP ($100 LRD)")
        print("3. VVIP ($180 LRD)")
        ticket_option = input("Choose a ticket option: ")
        if ticket_option == "1":
            OTHER()
        elif ticket_option == "2":
            vip()
        elif ticket_option == "3":
            vvip()
        else:
            print("Invalid ticket option.")
    elif option == "5":
        display_news()
    elif option == "4":
        print("Thank you for using the Liberia eFootball Gaming Day app.")
        break


