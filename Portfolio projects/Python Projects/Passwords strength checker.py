# Password Strength Checker

weak_passwords = ["123456", "password", "12345678", "qwerty", "abc123"]

password = input("Enter your password: ")

# Check length
if len(password) >= 8:
    length_ok = True
else:
    length_ok = False

# Check if it contains numbers or letters
contains_number = any(char.isdigit() for char in password)
contains_letter = any(char.isalpha() for char in password)

# Check if password is not a common weak password
not_common = password not in weak_passwords   # using != indirectly

print("\n----- Password Check Result -----")

if length_ok and (contains_number or contains_letter) and not_common:
    print("✅ Strong Password!")
else:
    print("❌ Weak Password!")

# Show details
print("\nDetails:")
print(f"- Length >= 8 : {length_ok}")
print(f"- Contains letters : {contains_letter}")
print(f"- Contains numbers : {contains_number}")
print(f"- Not a common weak password : {not_common}")




