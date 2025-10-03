from faker import Faker

rom = Faker()

i = 0

while i <= 10:
    print(rom.text()) 
    i = i + 1

print("Close")