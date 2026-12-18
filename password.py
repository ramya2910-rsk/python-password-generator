import random
lowercase = ("abcdefghijklmnopqrstuvwxyz")
uppercase = ("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
number = ("0123456789")
symbols = ("!@#$%^&*")
password = ""
try:
    n = int(input("Enter the length of password:"))
    if n <= 0:
        raise ValueError
except ValueError:
    print("Enter valid numbers")
else:
    for i in range(n):
        password += random.choice(lowercase+uppercase+number+symbols)
    print("password:", password)