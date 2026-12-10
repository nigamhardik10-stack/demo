print("Hello World")

import datetime
import webbrowser
import json
import os

FILE = "notes.json"


def load_notes():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []


def save_notes(notes):
    with open(FILE, "w") as f:
        json.dump(notes, f, indent=4)


def assistant():
    notes = load_notes()

    print("\n===== PYTHON PERSONAL ASSISTANT =====")
    print("Hello! How can I help you?")
    print("Type 'help' to see commands.")

    while True:
        command = input("\nYou: ").lower().strip()

        if command == "exit":
            print("Assistant: Goodbye!")
            break

        elif command == "help":
            print("""
Available Commands:
1. time
2. date
3. calculate
4. add note
5. show notes
6. google
7. youtube
8. exit
""")

        elif command == "time":
            print("Assistant:", datetime.datetime.now().strftime("%I:%M %p"))

        elif command == "date":
            print("Assistant:", datetime.date.today())

        elif command == "calculate":
            try:
                expression = input("Enter calculation: ")
                result = eval(expression, {"__builtins__": {}}, {})
                print("Result:", result)
            except Exception:
                print("Invalid calculation!")

        elif command == "add note":
            note = input("Enter your note: ")
            notes.append(note)
            save_notes(notes)
            print("Note saved successfully!")

        elif command == "show notes":
            if notes:
                for i, note in enumerate(notes, 1):
                    print(f"{i}. {note}")
            else:
                print("No notes available.")

        elif command == "google":
            query = input("What do you want to search? ")
            webbrowser.open(
                "https://www.google.com/search?q=" + query.replace(" ", "+")
            )

        elif command == "youtube":
            webbrowser.open("https://www.youtube.com")
            print("Opening YouTube...")

        else:
            print("Sorry, I don't understand that command.")


assistant()
