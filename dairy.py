
import datetime
import json

print("=" * 40)
print("      ASTHA'S LITTLE WORLD")
print("         MY SECRET DIARY")
print("=" * 40)

print()
print("Welcome to your personal diary!")
print("Your thoughts, your memories.")
print()

print("1. Create New Entry")
print("2. View Diary")
print("3. Search Entry")
print("4. Edit Entry")
print("5. Delete Entry")
print("6. Exit")




print()
choice = input("Choose your option: ")

if choice == "1":
    print("\n--- NEW DIARY ENTRY ---")

    title = input("Enter diary title: ")
    thought = input("Write your thoughts: ")

    try:
        with open("diary_entries.json", "r") as file:
            entries = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        entries = []

    new_entry = {
        "date": datetime.datetime.now().strftime("%d-%m-%Y %H:%M"),
        "title": title,
        "thoughts": thought
    }

    entries.append(new_entry)

    with open("diary_entries.json", "w") as file:
        json.dump(entries, file, indent=4)

    print("Entry saved successfully!")


    print("\nYour entry created successfully!")
    print("Title:", title)
    print("Thoughts:", thought)

elif choice == "2":

    try:
        with open("diary_entries.json", "r") as file:
            entries = json.load(file)

        if entries:
            print("\n--- MY DIARY ENTRIES ---")

            for entry in entries:
                print("\nDate:", entry["date"])
                print("Title:", entry["title"])
                print("Thoughts:", entry["thoughts"])
                print("-" * 30)

        else:
            print("Your diary is empty.")

    except FileNotFoundError:
        print("No diary entries found.")

    

elif choice == "6":
    print("Goodbye! See you again.")

else:
    print("This feature is coming soon!")





