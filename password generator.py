import random
import string
def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ""

    for i in range(length):
        password += random.choice(characters)

    return password


print("=" * 40)
print("       PASSWORD GENERATOR")
print("=" * 40)

while True:
    try:
        length = int(input("\nEnter password length: "))

        if length < 6:
            print("Password length should be at least 6.")
            continue

        password = generate_password(length)

        print("\nGenerated Password:", password)

        choice = input("\nGenerate another password? (Y/N): ").lower()

        if choice != "y":
            print("\nThank you for using Password Generator!")
            break

    except ValueError:
        print("Please enter a valid number.")
        