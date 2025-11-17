import random
import string

def random_string(length=8):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

def user_data():
    return {
        "email": f"{random_string()}@mail.com",
        "password": random_string(10),
        "name": random_string(6)
    }
