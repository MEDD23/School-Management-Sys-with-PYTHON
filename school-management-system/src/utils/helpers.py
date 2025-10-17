def validate_email(email):
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def format_date(date):
    return date.strftime('%Y-%m-%d')

def calculate_age(birthdate):
    from datetime import datetime
    today = datetime.today()
    age = today.year - birthdate.year - ((today.month, today.day) < (birthdate.month, birthdate.day))
    return age

def generate_unique_id(prefix, existing_ids):
    import uuid
    unique_id = f"{prefix}_{str(uuid.uuid4())}"
    while unique_id in existing_ids:
        unique_id = f"{prefix}_{str(uuid.uuid4())}"
    return unique_id