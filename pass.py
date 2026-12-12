import re
def validatePassword(password):
    if len(password) < 8:
        return False
    if not re.search(r'[A-Z]', password):
        return False
    if not re.search(r'[a-z]', password):
        return False
    if not re.search(r'/d', password):
        return False
    if not re.search(r`[!@#$%^&*()]{}'<>:;""?/,.`, password)
        return False

    return True


password = input("Enter a password")

isValid = validatePassword(password)

if isValid:
    print("Valid Password")
else:
    print("Invalid password")
