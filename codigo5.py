from faker import Faker
from faker.providers import internet

rom = Faker()

rom.add_provider(internet)

i = 0
ip = rom.ipv4_private()
name = rom.name_female()

while i <= 10:
    print(ip, name)
    i = i + 1
