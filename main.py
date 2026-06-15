def check_if_alphabet(char):
    # Ensure the input is exactly one character
    if len(char) != 1:
        return "Please enter a single character."
        
    # Method 1: The Pythonic way using built-in methods
    if char.isalpha():
        return f"'{char}' is an alphabet letter."
    else:
        return f"'{char}' is NOT an alphabet letter."

# Method 2: The manual way (useful if you are learning the logic for other languages)
def check_if_alphabet_manual(char):
    if len(char) != 1:
        return "Please enter a single character."
        
    # Checks if the character falls within the lowercase or uppercase ranges
    if ('a' <= char <= 'z') or ('A' <= char <= 'Z'):
        return f"'{char}' is an alphabet letter."
    else:
        return f"'{char}' is NOT an alphabet letter."

# --- Example Usage ---
test_input = 'g'

print("Using Method 1:", check_if_alphabet(test_input))
print("Using Method 2:", check_if_alphabet_manual(test_input))