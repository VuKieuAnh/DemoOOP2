import json
from pathlib import Path
from typing import List, Optional

from .student import Student

class StudentRepository:
    def __init__(self, storage_file: str = "data/students.json"):
        self.path = Path(storage_file)
        if not self.path.parent.exists():
            self.path.parent.mkdir(parents=True)
        if not self.path.exists():
            self._save([])

    def _load(self) -> List[Student]:
        with self.path.open("r", encoding="utf-8") as f:
            data = json.load(f)
        return [Student(**item) for item in data]

    def _save(self, students: List[Student]):
        with self.path.open("w", encoding="utf-8") as f:
            json.dump([s.to_dict() for s in students], f, ensure_ascii=False, indent=2)

    def all(self) -> List[Student]:
        return self._load()

    def find(self, student_id: int) -> Optional[Student]:
        students = self._load()
        for s in students:
            if s.id == student_id:
                return s
        return None

    def add(self, student: Student):
        students = self._load()
        students.append(student)
        self._save(students)

    def update(self, student_id: int, **kwargs) -> bool:
        students = self._load()
        for i, s in enumerate(students):
            if s.id == student_id:
                for k, v in kwargs.items():
                    if hasattr(s, k):
                        setattr(s, k, v)
                students[i] = s
                self._save(students)
                return True
        return False

    def delete(self, student_id: int) -> bool:
        students = self._load()
        new = [s for s in students if s.id != student_id]
        if len(new) == len(students):
            return False
        self._save(new)
        return True
