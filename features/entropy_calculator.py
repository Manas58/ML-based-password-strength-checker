import math
import string


def get_charset_size(password):
    charset = 0

    #26 possibilities for lowercase letters
    if any(c.islower() for c in password): 
        charset += 26

    #26 possibilities for uppercase letters
    if any(c.isupper() for c in password): 
        charset += 26

    #10 possibilities for digits
    if any(c.isdigit() for c in password): 
        charset += 10

    #32 possibilities for special characters
    if any(c in string.punctuation for c in password): 
        charset += 32

    return charset


def calculate_entropy(password):
    if not password: #return 0 if password is empty
        return 0.0

    charset = get_charset_size(password) 
    if charset == 0: #if password contains no valid characters, entropy is 0
        return 0.0

    #entropy is length of password times log2 of number of possible characters
    entropy = len(password) * math.log2(charset) 

    #round to 2 decimal places for better readability
    return round(entropy, 2) 