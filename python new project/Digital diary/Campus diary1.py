import os
from datetime import date

FILE = "mydiary.txt"


def load_entries():
    entries = []
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            for line in f:
                line = line.strip()
                if " | " in line:
                    d, text = line.split(" | ", 1)
                    entries.append([d, text])
    return entries


def save_entries(entries):
    with open(FILE, "w") as f:
        for d, text in entries:
            f.write(f"{d} | {text}\n")


def show_entries(entries):
    if not entries:
        print("\nNo entries yet.")
        return
    print()
    for i, (d, text) in enumerate(entries, start=1):
        print(f"{i}. [{d}] {text}")


def main():
    entries = load_entries()

    while True:
        print("\n1. Write entry")
        print("2. View all entries")
        print("3. Search by keyword")
        print("4. View by name")
        print("5. Edit entry")
        print("6. Remove entry")
        print("7. Exit")

        choice = input("Choose (1-7): ").strip()

        if choice == "1":
            text = input("Write your entry: ").strip()
            if not text:
                print("Entry can't be empty.")
            else:
                today = str(date.today())
                entries.append([today, text])
                save_entries(entries)
                print(f"Saved for {today}.")

        elif choice == "2":
            show_entries(entries)

        elif choice == "3":
            keyword = input("Keyword to search: ").strip().lower()
            matches = [e for e in entries if keyword in e[1].lower()]
            if matches:
                show_entries(matches)
            else:
                print("No matching entries found.")

        elif choice == "4":
            if not entries:
                print("No entries saved yet.")
                continue
            saved_dates = sorted(set(d for d, _ in entries))
            print("Saved names:", ", ".join(saved_names))
            pick = input("Enter name (alphabet): ").strip()
            matches = [e for e in entries if e[0] == pick]
            if matches:
                show_entries(matches)
            else:
                print("No entries for that name.")

        elif choice == "5":
            show_entries(entries)
            if not entries:
                continue
            try:
                num = int(input("Entry number to edit: ")) - 1
                if 0 <= num < len(entries):
                    new_text = input("New text: ").strip()
                    if new_text:
                        entries[num][1] = new_text
                        save_entries(entries)
                        print("Updated.")
                    else:
                        print("Entry can't be empty.")
                else:
                    print("Invalid number.")
            except ValueError:
                print("Enter a valid number.")

        elif choice == "6":
            show_entries(entries)
            if not entries:
                continue
            try:
                num = int(input("Entry number to remove: ")) - 1
                if 0 <= num < len(entries):
                    entries.pop(num)
                    save_entries(entries)
                    print("Removed.")
                else:
                    print("Invalid number.")
            except ValueError:
                print("Enter a valid number.")

        elif choice == "7":
            print("Diary closed. Bye Bye!")
            break

        else:
            print("Pick a number from 1 to 7.")


if __name__ == "__main__":
    main()