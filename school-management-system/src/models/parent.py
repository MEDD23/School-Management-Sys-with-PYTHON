class Parent:
    def __init__(self, name, contact_info):
        self.name = name
        self.contact_info = contact_info

    def update_contact_info(self, new_contact_info):
        self.contact_info = new_contact_info

    def __str__(self):
        return f"Parent(Name: {self.name}, Contact Info: {self.contact_info})"