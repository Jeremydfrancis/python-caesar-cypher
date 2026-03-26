import art
import subprocess
import platform

alphabet = [
    "a",
    "b",
    "c",
    "d",
    "e",
    "f",
    "g",
    "h",
    "i",
    "j",
    "k",
    "l",
    "m",
    "n",
    "o",
    "p",
    "q",
    "r",
    "s",
    "t",
    "u",
    "v",
    "w",
    "x",
    "y",
    "z",
]


def clear_terminal():
    platform.system()
    # Returns the system/OS name, such as 'Linux', 'Darwin', 'Java', 'Windows'.
    # An empty string is returned if the value cannot be determined.
    # https://docs.python.org/3/library/platform.html
    if platform.system() == "Windows":
        subprocess.run("cls", shell=True)
        # args is required for all calls and should be a string, or a sequence of program arguments.
        # https://docs.python.org/3/library/subprocess.html#frequently-used-arguments
    else:
        subprocess.run("clear", shell=True)


def encrypt(original_text, shift_amount):
    cipher_text = ""
    for letter in original_text:
        if letter not in alphabet:
            cipher_text += letter
        else:
            shifted_position = alphabet.index(letter) + shift_amount
            shifted_position %= len(alphabet)
            cipher_text += alphabet[shifted_position]
    print(f"Here is the encoded result: {cipher_text}")


def decrypt(original_text, shift_amount):
    decipher_text = ""
    for letter in original_text:
        if letter not in alphabet:
            decipher_text += letter
        else:
            shifted_position = alphabet.index(letter) - shift_amount
            shifted_position %= len(alphabet)
            decipher_text += alphabet[shifted_position]
    print(f"Here is the decoded result: {decipher_text}")


def caesar(d):
    if d == "encode":
        encrypt(text, shift)
    else:
        decrypt(text, shift)


while True:
    clear_terminal()
    print(art.logo)
    q = input("Enter (q) to exit program, otherwise hit enter to continue:").lower()
    if q == "q":
        break
    else:
        direction = input(
            "Type 'encode' to encrypt, type 'decode' to decrypt:\n"
        ).lower()
        text = input("Type your message:\n").lower()
        shift = int(input("Type the shift number:\n"))
        caesar(direction)
        input("\n...............PRESS ENTER TO START NEW ITERATION...............")
