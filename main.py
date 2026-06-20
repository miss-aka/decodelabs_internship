password = input("Enter your password:")

lowercase = set("abcdefghijklmnopqrstuvwxyz")
uppercase = set("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
digits = set("0123456789")
special_characters = set("!@#$%^&*()-_=+[]{}|;:',.<>?") 

has_lowercase = False
has_uppercase = False
has_digit = False
has_special = False

for char in password:
    if char in lowercase:
        has_lowercase = True
    elif char in uppercase:
        has_uppercase = True
    elif char in digits:
        has_digit = True
    elif char in special_characters:
        has_special = True

type_count = has_lowercase + has_uppercase + has_digit + has_special

if len(password) < 6 or type_count == 1:
    print("weak password ❌")
elif len(password) >= 6 and type_count == 2:
    print("moderate password ⚠️")
elif len(password) >= 8 and type_count >= 3:
    print("Password is strong.✅")
else:
    print("very weak password ❌")