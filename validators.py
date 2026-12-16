# Author: Elizabeth Stockbauer
# Input validation. Each function returns a cleaned value or raises a
# ValueError with a friendly message that the GUI can show to the user.


def validate_id(id_text):
    id_text = id_text.strip()
    if not id_text.isdigit() or len(id_text) != 4:
        raise ValueError("Patient ID must be exactly 4 digits.")
    return id_text


def validate_name(name_text):
    name = name_text.strip()
    if name == "":
        raise ValueError("Name cannot be empty.")
    for character in name:
        if not (character.isalpha() or character in " -'"):
            raise ValueError("Name can only contain letters, spaces, hyphens, and apostrophes.")
    return name


def validate_age(age_text):
    try:
        age = int(age_text.strip())
    except ValueError:
        raise ValueError("Age must be a whole number.")
    if age < 0 or age > 120:
        raise ValueError("Age must be between 0 and 120.")
    return age


def validate_reason(reason_text):
    reason = reason_text.strip()
    if reason == "":
        raise ValueError("Reason for visit cannot be empty.")
    if len(reason) > 60:
        raise ValueError("Reason must be 60 characters or fewer.")
    return reason
