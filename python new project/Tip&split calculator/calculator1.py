def calculate_tip(bill, tip_percent):
    return bill * (tip_percent / 100)


def split_evenly(total, people):
    return total / people


def split_unequally(total, people):
    shares = []
    print("\nEnter each person's name and share % (should add up to 100%):")

    for i in range(people):
        name = input(f"Person {i + 1} name: ").strip() or f"Person {i + 1}"
        pct = float(input(f"{name}'s share (%): "))
        shares.append((name, pct))

    total_pct = sum(pct for _, pct in shares)
    if abs(total_pct - 100) > 0.01:
        print(f"Those add up to {total_pct}%, not 100%. Run again to fix.")
        return None

    return [(name, pct, total * (pct / 100)) for name, pct in shares]


def main():
    try:
        bill = float(input("Enter the bill amount: ₹"))
        tip_percent = float(input("Enter tip percentage (e.g. 5, 10, 15, 20): "))
        people = int(input("How many people are splitting? "))
    except ValueError:
        print("Please enter valid numbers.")
        return

    if bill <= 0 or tip_percent < 0 or people <= 0:
        print("Bill and people must be greater than 0, and tip can't be negative.")
        return

    tip = calculate_tip(bill, tip_percent)
    total = bill + tip

    print("\n--- Bill Summary ---")
    print(f"Bill:  ₹{bill:.2f}")
    print(f"Tip ({tip_percent}%): ₹{tip:.2f}")
    print(f"Total: ₹{total:.2f}")

    mode = input("\nSplit evenly? (y/n): ").strip().lower()

    if mode == "y":
        per_person = split_evenly(total, people)
        print(f"\nEach person pays: ₹{per_person:.2f}")
    else:
        breakdown = split_unequally(total, people)
        if breakdown:
            print("\n--- Final Breakdown ---")
            for name, pct, amount in breakdown:
                print(f"{name} ({pct}%): ₹{amount:.2f}")


if __name__ == "__main__":
    main()