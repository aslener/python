def caesar(text, shift, encrypt=True):
    """
    Encrypts or decrypts text using the Caesar cipher.

    Parameters:
        text (str): The input string.
        shift (int): Number of positions to shift (1–25).
        encrypt (bool): True for encryption, False for decryption.

    Returns:
        str: The transformed string.
    """
    if not isinstance(shift, int):
        return 'Shift must be an integer value.'

    if shift < 1 or shift > 25:
        return 'Shift must be an integer between 1 and 25.'

    alphabet = 'abcdefghijklmnopqrstuvwxyz'

    if not encrypt:
        shift = - shift
    
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
    encrypted_text = text.translate(translation_table)
    return encrypted_text

def encrypt(text, shift):
    """Encrypt text using Caesar cipher."""
    return caesar(text, shift)
    
def decrypt(text, shift):
    """Decrypt text using Caesar cipher."""
    return caesar(text, shift, encrypt=False)
encrypt_text=encrypt("Welcome to Github",5)
print("Text Encrypted to:", encrypt_text)
encrypted_text = 'Pbhentr vf sbhaq va hayvxryl cynprf.'
print("Text to be decrypted:", encrypted_text)
decrypted_text = decrypt(encrypted_text,13)
print("Decrypted text:",decrypted_text)