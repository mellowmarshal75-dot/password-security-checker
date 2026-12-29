import re
from pathlib import Path

DATASET_PATH = Path(__file__).parent / "dataset" / "common_passwords.txt"


def load_common_passwords():
    if not DATASET_PATH.exists():
        return set()

    with open(DATASET_PATH, "r", encoding="utf-8") as file:
        return {line.strip().lower() for line in file if line.strip()}


def check_password(password):
    common_passwords = load_common_passwords()
    weaknesses = []
    score = 0

    if password.lower() in common_passwords:
        weaknesses.append("This is a commonly used password.")
    else:
        score += 1

    if len(password) >= 12:
        score += 1
    else:
        weaknesses.append("Use at least 12 characters.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        weaknesses.append("Add an uppercase letter.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        weaknesses.append("Add a lowercase letter.")

    if re.search(r"\d", password):
        score += 1
    else:
        weaknesses.append("Add a number.")

    if re.search(r"[^A-Za-z0-9]", password):
        score += 1
    else:
        weaknesses.append("Add a special character.")

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return {
        "strength": strength,
        "score": score,
        "weaknesses": weaknesses
    }