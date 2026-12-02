
# Caesar Cipher - Encryption and Decryption
print("===================================")
print("       CAESAR CIPHER PROJECT")
print("   Text Encryption & Decryption")
print("===================================")

# Get input from the user
message = input("\nEnter your message: ")
shift = int(input("Enter the shift key: "))


# Encryption Function
def encrypt(text, key):
    encrypted_text = ""

    for char in text:

        # Check for uppercase letters
        if 'A' <= char <= 'Z':
            cipher_char = chr((ord(char) - 65 + key) % 26 + 65)
            encrypted_text += cipher_char

        # Check for lowercase letters
        elif 'a' <= char <= 'z':
            cipher_char = chr((ord(char) - 97 + key) % 26 + 97)
            encrypted_text += cipher_char

        # Preserve spaces, numbers and punctuation
        else:
            encrypted_text += char

    return encrypted_text


# Decryption Function
def decrypt(text, key):
    decrypted_text = ""

    for char in text:

        # Check for uppercase letters
        if 'A' <= char <= 'Z':
            original_char = chr((ord(char) - 65 - key) % 26 + 65)
            decrypted_text += original_char

        # Check for lowercase letters
        elif 'a' <= char <= 'z':
            original_char = chr((ord(char) - 97 - key) % 26 + 97)
            decrypted_text += original_char

        # Preserve spaces, numbers and punctuation
        else:
            decrypted_text += char

    return decrypted_text


# Perform Encryption
encrypted_message = encrypt(message, shift)

# Perform Decryption
decrypted_message = decrypt(encrypted_message, shift)


# Display Results
print("\n========== RESULTS ==========")

print("Original Message  :", message)
print("Shift Key         :", shift)
print("Encrypted Message :", encrypted_message)
print("Decrypted Message :", decrypted_message)

print("=============================")
print("Encryption and Decryption Completed!")
