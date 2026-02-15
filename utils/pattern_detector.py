import os

#direct os to the data folder where weak_passwords.txt is located
WEAK_FILE = os.path.join( 
    os.path.dirname(__file__),
    "..",
    "data",
    "raw",
    "weak_passwords.txt"
)


def load_weak_passwords():
    weak = set()

    try:
        with open(WEAK_FILE, "r") as f:
            for line in f:
                weak.add(line.strip().lower())
    except: #handles missing file exception
        pass

    return weak


WEAK_PASSWORDS = load_weak_passwords()


def is_common(password):
    return password.lower() in WEAK_PASSWORDS

#(unique characters <= total character / 2) means there is a lot of repetition in the => weak
def has_repetition(password):
    return len(set(password)) <= len(password) / 2


def has_sequence(password):
    sequences = [
        "123456789",
        "abcdefghijklmnopqrstuvwxyz",
        "qwertyuiop"
    ]

    p = password.lower()

    for seq in sequences:
        if p in seq:
            return True

    return False