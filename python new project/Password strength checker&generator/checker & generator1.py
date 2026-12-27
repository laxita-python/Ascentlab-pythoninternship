import secrets
import string

CONFUSING_CHARS = "0Ol1I"

def check_strength(password):
    score = 0
    tips = []

    # Check length
    if len(password) >= 9:
        score += 1
    else:
        tips.append("Use at least 9 characters.")

    # Extra point for longer passwords
    if len(password) >= 12:
        score += 1

    # Check for uppercase, lowercase, numbers, and symbols
    if any(ch.isupper() for ch in password):
        score += 1
    else:
        tips.append("Add an uppercase letter (A-Z).")

    if any(ch.isdigit() for ch in password):
        score += 1
    else:
        tips.append("Add a number (0-9).")

    if any(ch in string.punctuation for ch in password):
        score += 1
    else:
        tips.append("Add a symbol (like ! @ # $).")

    # Turn the score into a simple label
    if score <= 3:
        rating = "Weak"
    elif score <= 5:
        rating = "Medium"
    else:
        rating = "Strong"

    print(f"\nRating: {rating} ({score}/7)")
    if tips:
        print("How to improve it:")
        for tip in tips:
            print(f" - {tip}")

def generate_password():
    try:
        length = int(input("\nPassword length (e.g. 12): "))
        if length < 4:
            print("Let's make it at least 4 characters so it's useful.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return

    use_upper = input("Include uppercase letters? (y/n): ").lower() == "y"
    use_lower = input("Include lowercase letters? (y/n): ").lower() == "y"
    use_digits = input("Include numbers? (y/n): ").lower() == "y"
    use_symbols = input("Include symbols? (y/n): ").lower() == "y"
    skip_confusing = input("Exclude confusing characters (0, O, l, 1, I)? (y/n): ").lower() == "y"

    # Build the pool of allowed characters
    pool = ""
    if use_upper:
        pool += string.ascii_uppercase
    if use_lower:
        pool += string.ascii_lowercase
    if use_digits:
        pool += string.digits
    if use_symbols:
        pool += string.punctuation

    if skip_confusing:
        pool = "".join(ch for ch in pool if ch not in CONFUSING_CHARS)

    if not pool:
        print("You need to pick at least one character type.")
        return

    # Pick random characters securely
    password = "".join(secrets.choice(pool) for _ in range(length))
    print(f"\nGenerated password: {password}")
    check_strength(password)

def main():
    while True:
        print("\n--- Password Tool ---")
        print("1. Check password strength")
        print("2. Generate a new password")
        print("3. Quit")

        choice = input("Choose an option (1/2/3): ").strip()

        if choice == "1":
            pwd = input("Enter the password to check: ")
            check_strength(pwd)
        elif choice == "2":
            generate_password()
        elif choice == "3":
            print("Bye!")
            break
        else:
            print("Invalid choice. Please type 1, 2, or 3.")

if __name__ == "__main__":
    main()