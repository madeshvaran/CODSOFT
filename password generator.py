import random
import string

def generate_password(length):
    if length <= 0:
        return "Invalid length! Please enter a positive number."
    
    # All possible characters
    characters = string.ascii_letters + string.digits + string.punctuation
    
    # Generate password
    password = ''.join(random.choice(characters) for _ in range(length))
    
    return password

# User input
try:
    length = int(input("Enter the desired password length: "))
    password = generate_password(length)
    print("Generated Password:", password)
except ValueError:
    print("Please enter a valid number!")