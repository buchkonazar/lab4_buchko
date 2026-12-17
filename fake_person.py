"""Бібліотека Faker: генерація вигаданої людини."""
from faker import Faker


def fake_person() -> dict:
    """Повертає випадкові ім'я, адресу та email."""
    fake = Faker("uk_UA")
    Faker.seed(1)
    return {
        "name": fake.name(),
        "address": fake.address().replace("\n", ", "),
        "email": fake.email(),
    }
