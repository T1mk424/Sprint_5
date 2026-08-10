import uuid

def generate_test_email():

    return f"{uuid.uuid4().hex[:8]}@mail.ru"