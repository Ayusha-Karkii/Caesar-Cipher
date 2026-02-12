
#Ayusha Karki 2418129


import os
#function to display welcome message
def welcome():
    print("Welcome to Caesar Cipher")
    print("This program encrypts and decrypts text with Caesar Cipher")
#function to get user input for mode and source
def enter_message():
    """
    Get user input for mode and source.

    Returns:
    - mode: 'e' for encryption, 'd' for decryption.
    - message: The message to be encrypted/decrypted (if source is console).
    - filename: The filename containing messages (if source is file).
    """
    while True:
        mode = input("Would you like to encrypt(e) or decrypt(d)?").lower()
        if mode in ['e', 'd']:
            break
        else:
            print("Invalid mode")
            
    while True:
        source = input("Would you like to read from a file (f) or the console (c)?")
        if source in ['c', 'f']:
            break
        else:
            print("Invalid input. Please type 'c' for console or 'f' for file")

    if source == 'c':
        message = input(f"What message would you like to input {mode}:")
        return mode, message, None
    elif source == 'f':
        while True:
            filename = input("Enter the filename: ")
            if os.path.isfile(filename):
                break
            else:
                print("Invalid Filename")
        return mode, None, filename
#function to encrypt a message
def encrypt(message, shift):
    """
    Encrypts a message using Caesar Cipher.

    Parameters:
    - message: The message to be encrypted.
    - shift: The shift value for encryption.

    Returns:
    - encrypted_message: The encrypted message.
    """
    encrypted_chars = [shift_char(char, shift) for char in message]
    return ''.join(encrypted_chars)
#function to decrypt a message
def decrypt(message, shift):
    """
    Decrypts a message using Caesar Cipher.

    Parameters:
    - message: The message to be decrypted.
    - shift: The shift value for decryption.

    Returns:
    - decrypted_message: The decrypted message.
    """
    return encrypt(message, -shift)
#function to shift a character by a given amount
def shift_char(char, shift):
    if 'a' <= char <= 'z':
        return chr((ord(char) + shift - ord('a')) % 26 + ord('a')).upper()
    elif 'A' <= char <= 'Z':
        return chr((ord(char) + shift - ord('A')) % 26 + ord('A'))
    else:
        return char
#function to check if a file exists
def is_file(filename):
    """
    Checks if a file exists.

    Parameters:
    - filename: The name of the file to check.

    Returns:
    - exists: True if the file exists, False otherwise.
    """
    return os.path.isfile(filename)
#function to write messages to a file
def write_messages(messages):
    """
    Writes messages to a file.

    Parameters:
    - messages: A list of messages to be written to the file.
    """
    with open('results.txt', 'w') as file:
        for message in messages:
            file.write(message + '\n')
    print("Outputs written to results.txt")
#function to process messages from a file
def process_file(filename, mode, shift):
    """
    Processes messages from a file.

    Parameters:
    - filename: The name of the file containing messages.
    - mode: 'e' for encryption, 'd' for decryption.
    - shift: The shift value for encryption/decryption.

    Returns:
    - result_messages: A list of processed messages.
    """
    if not is_file(filename):
        print("Invalid filename")
        return []
    with open(filename, 'r') as file:
        messages = [line.strip() for line in file]
    result_messages = [
        encrypt(message, shift) if mode == 'e' else decrypt(message, shift)
        for message in messages
    ]
    print("Processed messages:")
    for i in range(len(messages)):
        original = messages[i]
        result = result_messages[i]
        print(f"Original: {original} | Result: {result}")
    return result_messages

def message_or_file():
    """Prompt user for message mode and source."""
    while True:
        mode = input("Would you like to encrypt(e) or decrypt(d)?").lower()
        if mode in ['e', 'd']:
            break
        else:
            print("Invalid mode")
            
    while True:
        source = input("Would you like to read from a file (f) or the console (c)?")
        if source in ['c', 'f']:
            break
        else:
            print("Invalid input. Please type 'c' for console or 'f' for file")

    if source == 'c':
        message = input(f"What message would you like to input {mode}:")
        return mode, message, None
    elif source == 'f':
        while True:
            filename = input("Enter the filename: ")
            if os.path.isfile(filename):
                break
            else:
                print("Invalid Filename")
        return mode, None, filename
#main function
def main():
    """Main function to run the Caesar Cipher program."""
    welcome()
    while True:
        mode, message, filename = message_or_file()
        while True:
            shift_str = input("Enter a shift number:")
            if shift_str.isdigit():
                shift = int(shift_str)
                break
            else:
                print("Invalid shift. Please enter a valid integer")

        if filename:
            result_messages = process_file(filename, mode, shift)
            write_messages(result_messages)
        else:
            result_message = encrypt(message, shift) if mode == 'e' else decrypt(message, shift)
            print(result_message)

        while True:
            another = input("Would you like to encrypt or decrypt another message? (y/n): ")
            if another.lower() == 'y':
                break
            elif another.lower() == 'n':
                print("Thanks for using the program, goodbye!")
                exit()
#call the main function when script is run
if __name__=="__main__":
    main()
