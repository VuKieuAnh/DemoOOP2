from dataclasses import dataclass, asdict
from typing import List

@dataclass
class Student:
    id: int
    name: str
    age: int
    major: str

    def to_dict(self):
        return asdict(self)
