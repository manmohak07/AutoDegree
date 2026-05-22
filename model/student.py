from dataclasses import dataclass

@dataclass
class Student:
    roll_no: str
    name: str
    stream: str

    @property
    def email(self) -> str:
        return f"{self.stream}_{self.roll_no}_{self.name}@university.edu.in"