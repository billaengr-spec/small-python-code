sma.py
import random
secret_number=random.randint(1,6)
number=int(input("enter the number:"))
if number==secret_number:
    print("suecc")
else:
    print("invalid")