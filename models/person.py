class Person:
    def __init__(self, pid: int, name: str):
        self.pid = pid
        self.name = name
    def info(self) -> str:
        return f"Person(ID={self.pid}, Name={self.name})"
