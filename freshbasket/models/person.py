class Person:
    def __init__(self, person_id: str, name: str, age: int, phone: str):
        self.person_id = person_id
        self.name = name
        self.age = age
        self.phone = phone

    def __str__(self) -> str:
        return f"ID: {self.person_id} | Name: {self.name} | Age: {self.age} | Phone: {self.phone}"