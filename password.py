password = input("Enter a password: ")

length = len(password)

has_upper = False
has_lower = False
has_digit = False
has_symbol = False

for letter in password:
    if letter.isupper():
        has_upper = True
    if letter.islower():
        has_lower = True
    if letter.isdigit():
        has_digit = True
    if letter in "!@#$%^&*":
        has_symbol = True

score = 0

if length >= 8:
    score = score + 1

if has_upper:
    score = score + 1

if has_lower:
    score = score + 1

if has_digit:
    score = score + 1

if has_symbol:
    score = score + 1

print("Length:", length)
print("Has uppercase:", has_upper)
print("Has lowercase:", has_lower)
print("Has number:", has_digit)
print("Has symbol:", has_symbol)
print("Score:", score, "out of 5")

if score <= 2:
    print("Your password is WEAK")
elif score <= 4:
    print("Your password is OK")
else:
    print("Your password is STRONG")

