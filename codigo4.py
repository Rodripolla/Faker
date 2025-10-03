from faker import Faker
from faker.providers import internet

rom = Faker()

rom.add_provider(internet)

print(rom.ipv4_private())

