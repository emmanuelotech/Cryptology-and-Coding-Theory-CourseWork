from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
import base64

#Prompt the user to ente some inpformation with regards to the key and plaintext that will be engcrypted.
plaintext = input("Enter the plaintext message: ").encode()
key_input = input("Enter the secret key (at least 16 characters): ").encode()

# Ensure key length is valid (16, 24, or 32 bytes)
if len(key_input) < 16:
    raise ValueError("Key must be at least 128 bits (16 characters).")

# Use first 16 bytes for AES-128
key = key_input[:16] #Slicing it

# Encryption part of the code.
# Generate random Initialization Vector..lk
iv = get_random_bytes(16)               
cipher_encrypt = AES.new(key, AES.MODE_CBC, iv)
ciphertext = cipher_encrypt.encrypt(pad(plaintext, AES.block_size))

# Encode for safe display
encrypted_data = base64.b64encode(iv + ciphertext)
print("\nEncrypted (Base64):", encrypted_data.decode())

#Decryption
decoded_data = base64.b64decode(encrypted_data)
iv = decoded_data[:16]
ciphertext = decoded_data[16:]

cipher_decrypt = AES.new(key, AES.MODE_CBC, iv)
decrypted_plaintext = unpad(cipher_decrypt.decrypt(ciphertext), AES.block_size)

print("Decrypted Message For the User:", decrypted_plaintext.decode())