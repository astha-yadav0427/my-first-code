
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

    print("\nYour entry created successfully!")
    print("Title:", title)
    print("Thoughts:", thought)

elif choice == "2":
    print("Your diary is empty.")

elif choice == "6":
    print("Goodbye! See you again.")

else:
    print("This feature is coming soon!")





