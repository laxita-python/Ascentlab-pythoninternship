slang = {
    "jugaad": "A clever, makeshift fix for a problem.",
    "proxy": "Marking attendance for an absent friend in class.",
    "bunk": "Skipping a lecture on purpose.",
    "scene": "The current situation (e.g. 'what's the scene?').",
    "mugging": "Memorizing notes nonstop right before an exam.",
    "backbencher": "The student who always sits on the last bench."
}

while True:
    print("\n1. Search  2. Add  3. Edit  4. Delete  5. Show all  6. Exit")
    choice = input("Choose (1-6): ").strip()

    if choice == "1":
        word = input("Enter slang: ").strip().lower()
        print(slang.get(word, "Not found in dictionary."))

    elif choice == "2":
        word = input("New slang: ").strip().lower()
        if not word:
            print("Term can't be empty.")
        elif word in slang:
            print("Already exists! Use Edit instead.")
        else:
            slang[word] = input("Meaning: ").strip()
            print("Added.")

    elif choice == "3":
        word = input("Slang to edit: ").strip().lower()
        if word in slang:
            slang[word] = input("New meaning: ").strip()
            print("Updated.")
        else:
            print("Term not found.")

    elif choice == "4":
        word = input("Slang to delete: ").strip().lower()
        if slang.pop(word, None) is not None:
            print("Deleted.")
        else:
            print("Term not found.")

    elif choice == "5":
        if not slang:
            print("Dictionary is empty.")
        for word, meaning in slang.items():
            print(f"- {word}: {meaning}")

    elif choice == "6":
        print("Bye!")
        break

    else:
        print("Pick a number from 1 to 6.")