import random


def generate_login():
    return f"nursultan_abdilmanov_52_{random.randint(1000, 9999)}@yandex.ru"


def generate_password():
    return str(random.randint(100000, 999999))