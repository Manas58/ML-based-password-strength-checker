import math

GUESSES_PER_SECOND = 10_000_000_000  # 10 billion guesses/sec


def estimate_crack_time(entropy):
    combinations = 2 ** entropy
    seconds = combinations / GUESSES_PER_SECOND

    return format_time(seconds)


def format_time(seconds):
    if seconds < 1:
        return "Instantly"

    minutes = seconds / 60
    hours = seconds / 3600
    days = seconds / 86400
    years = seconds / 31536000

    if seconds < 60:
        return f"{int(seconds)} seconds"

    if minutes < 60:
        return f"{int(minutes)} minutes"

    if hours < 24:
        return f"{int(hours)} hours"

    if days < 365:
        return f"{int(days)} days"

    if years < 1000:
        return f"{int(years)} years"

    return "Millions of years"