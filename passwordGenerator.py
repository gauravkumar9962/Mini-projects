import string
import secrets

def generate_strong_password(length=16,use_upper=True,use_lower=True,use_digits=True,use_special=True):
    if length < (use_upper + use_lower + use_digits + use_special):
        raise ValueError("Password length is too short for the selected character sets.")
    
    pools = []
    guaranteed_chars = []
    if use_upper:
        pools.append(string.ascii_uppercase)
        guaranteed_chars.append(secrets.choice(string.ascii_uppercase))
    if use_lower:
        pools.append(string.ascii_lowercase)
        guaranteed_chars.append(secrets.choice(string.ascii_lowercase))
    if use_digits:
        pools.append(string.digits)
        guaranteed_chars.append(secrets.choice(string.digits))
    if use_special:
        pools.append(string.punctuation)
        guaranteed_chars.append(secrets.choice(string.punctuation))

    if not pools:
        raise ValueError("At least one character set must be selected.")
    
    all_allowed_chars = "".join(pools)

    remaining_length = length - len(guaranteed_chars)
    remaining_chars = [secrets.choice(all_allowed_chars) for _ in range(remaining_length)]

    password_list = guaranteed_chars + remaining_chars
    secrets.SystemRandom().shuffle(password_list)

    return "".join(password_list)

print("Default Secure Password: ", generate_strong_password())
print("Long Password: ",generate_strong_password(length=24))
print("Alphanumeric Only: ",generate_strong_password(length=14, use_special=False))