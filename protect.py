import base64
import os


def encrypt_file(input_file, output_file):
    try:
        with open(input_file, "rb") as file:
            data = file.read()

        encrypted_data = base64.b64encode(data)

        with open(output_file, "wb") as file:
            file.write(encrypted_data)

        print("\n✅ File encrypted successfully!")
        print(f"Encrypted file saved as: {output_file}")

    except FileNotFoundError:
        print("\n❌ Input file not found.")


def decrypt_file(input_file, output_file):
    try:
        with open(input_file, "rb") as file:
            encrypted_data = file.read()

        decrypted_data = base64.b64decode(encrypted_data)

        with open(output_file, "wb") as file:
            file.write(decrypted_data)

        print("\n✅ File decrypted successfully!")
        print(f"Decrypted file saved as: {output_file}")

    except FileNotFoundError:
        print("\n❌ Encrypted file not found.")

    except Exception:
        print("\n❌ Invalid encrypted file.")


def menu():

    while True:

        print("*** File Protection Utility ***")
        print("1. Encrypt File")
        print("2. Decrypt File")
        print("3. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            input_file = input("Enter file name to encrypt: ")
            output_file = "encrypted.txt"

            encrypt_file(input_file, output_file)

        elif choice == "2":

            input_file = "encrypted.txt"
            output_file = "decrypted.txt"

            decrypt_file(input_file, output_file)

        elif choice == "3":

            print("\nThank You!")
            break

        else:
            print("\n❌ Invalid Choice")


if __name__ == "__main__":
    menu()