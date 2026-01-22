from models.person import Person

class Student(Person):
    def __init__(self, sid: int, name: str, age: int):
        super().__init__(sid, name)
        self.age = age

    # Polymorphism: overrides Person.info()
    def info(self) -> str:
        return f"Student(ID={self.pid}, Name={self.name}, Age={self.age})"

