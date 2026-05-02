'''
Rachel Price
IS 303 - A01

Password Time
This program estimates how long a brute-force attack would take to crack a password

Inputs:
- Username (String)
- Password (String)
- character set size (e.g., 26 for lowercase, 62 for mixed) (int)

Processes:
- Convert password and characters to numbers
- Calculate Combinations = character set size ^ password length
- Seconds = combinations / guesses per second (assume 1 billion)

Outputs:
- Print username, password length and how long it took to crack the password

'''

username = input("What is your username? ")
password = input("What is your password? ")

GUESSES_PER_SECOND = 1_000_000_000
print("What type of characters does your password use? ")
print("1 - Lowercase letters only (a-z)")
print("2 - Lowercase + Uppercase (a-z, A-Z)")
print("3 - Lowercase + Uppercase + Numbers (a-z, A-Z, 0-9)")
print("4 - All of the above + Symbols")

choice = input("Enter 1, 2, 3 or 4: ")

if choice == "1":
    charset_size = 26
elif choice == "2":
    charset_size = 52
elif choice == "3":
    charset_size = 62
else:
    charset_size = 95

password_length = len(password)
combinations = charset_size ** password_length
seconds = combinations / GUESSES_PER_SECOND

print(f"Username: {username}")
print(f"Password Length: {password_length}")
print(f"Time to crack (seconds): {seconds:,.0f}")
