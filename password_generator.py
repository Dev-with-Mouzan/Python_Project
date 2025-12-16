import random
import string

def generate_password(length=12):
    if length < 4:
        print("Password length should be at least 4")
        return None

    # Define character sets
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    digits = string.digits
    symbols = string.punctuation

    # Ensure at least one of each
    password = [
        random.choice(lower),
        random.choice(upper),
        random.choice(digits),
        random.choice(symbols)
    ]

    # Fill the rest
    all_chars = lower + upper + digits + symbols
    password += [random.choice(all_chars) for _ in range(length - 4)]

    # Shuffle the result
    random.shuffle(password)
    return ''.join(password)

if __name__ == "__main__":
    print("Password Generator")
    try:
        length = int(input("Enter password length: "))
        pwd = generate_password(length)
        if pwd:
            print(f"Generated Password: {pwd}")
    except ValueError:
        print("Invalid input. Please enter a number.")
