import csv
from typing import List, Dict
from dataclasses import dataclass

@dataclass
class Student:
    student_id:int
    last_name:str
    first_name:str
    father_name:str
    birth_year:int
    gender:str
    avg_mark:float
    class_id:int

@dataclass
class Class:
    class_id:int
    grade:int
    section:str
    students:List[Student]
#переведення на наступний рік(1клас - зникає)
    def promote(self):
        if self.grade == 11:
            return None
        self.grade += 1
#оновлення class_id для students.csv
        for student in self.students:
            student.class_id = self.class_id
        return self

class School:
    def __init__(self):
        self.classes:Dict[int, Class] = {}
        self.students:List[Student] = []
#завантаження файлів .csv
    def load_classes(self, filename: str):
        with open(filename, encoding="utf-8") as f:
            reader = csv.DictReader(f, delimiter=";")
            for row in reader:
                class_obj = Class(
                    class_id=int(row["class_id"]),
                    grade=int(row["grade"]),
                    section=row["section"],
                    students=[]
                )
                self.classes[class_obj.class_id] = class_obj

    def load_students(self, filename: str):
        with open(filename, encoding="utf-8") as f:
            reader = csv.DictReader(f, delimiter=";")
            for row in reader:
                student =Student(
                    student_id=int(row["student_id"]),
                    last_name=row["last_name"],
                    first_name=row["first_name"],
                    father_name=row["father_name"],
                    birth_year=int(row["birth_year"]),
                    gender=row["gender"],
                    avg_mark=float(row["avg_mark"]),
                    class_id=int(row["class_id"])
                )
                self.students.append(student)
#додаємо учнів до їхніх класів
                self.classes[student.class_id].students.append(student)
#загальна программа
    def total_students(self):
        return len(self.students)

    def gender_percent(self):
        boys = len([s for s in self.students if s.gender == "M"])
        girls = len([s for s in self.students if s.gender == "F"])
        total = len(self.students)
        return boys/total*100, girls/total*100

    def avg_students_per_class(self):
        return sum(len(c.students) for c in self.classes.values()) / len(self.classes)

    def max_class(self):
        max_c= max(self.classes.values(),key=lambda c: len(c.students))
        return max_c, len(max_c.students)

    def min_class(self):
        min_c = min(self.classes.values(), key=lambda c: len(c.students))
        return min_c, len(min_c.students)
#переведення класів
    def promote_all(self):
        new_classes = {}

        for class_id,cl in self.classes.items():
            promoted = cl.promote()

            if promoted is not None:
                new_classes[class_id] = promoted

        self.classes = new_classes

#программа виведення результатів
def print_statistics(school:School):
    print("\n===== СТАТИСТИКА =====")
    print(f"Загальна кількість учнів: {school.total_students()}")

    boys,girls = school.gender_percent()
    print(f"Хлопців:{boys:.2f}%, Дівчат:{girls:.2f}%")

    print(f"Середня кількість учнів у класі:{school.avg_students_per_class():.1f}")

    max_class,max_count = school.max_class()
    print(f"Максимальний клас:{max_class.grade}{max_class.section} — {max_count} учнів")

    min_class,min_count = school.min_class()
    print(f"Мінімальний клас:{min_class.grade}{min_class.section} — {min_count} учнів")

def main():
    school = School()
    school.load_classes("classes.csv")
    school.load_students("students.csv")
#статистика
    print_statistics(school)
#переведення класів
    print("\nСтатистика після переведення класів")
    school.promote_all()
#статистика після переведення
    print_statistics(school)

if __name__ == "__main__":
    main()