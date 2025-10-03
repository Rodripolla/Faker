from faker import Faker

rom = Faker()

for _ in range(10):
  print(rom.name())