passkey = input("please enter password: ")
if len(passkey) < 7:
    print("password is weak")
    

has_upper = False
has_lower = False
has_digit = False
has_symbol = False

for char in passkey:
    if char.isupper():
        has_upper = True

for char in passkey:
    if char.islower():
        has_lower = True

for digit in passkey:
    if digit.isdigit():
        has_digit = True

for symbol in passkey:
    if not char.isalnum():
        has_symbol = True


    
if has_upper and has_lower and has_digit and has_symbol:
        print("GodLike")
else:
    print("Password Is Weak")
