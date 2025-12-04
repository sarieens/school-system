from dataclasses import dataclass
from typing import List
import csv

#класи пацівників
@dataclass
class Employee:
    id:int
    name:str
    base:float

    def calc(self) -> float:
        return self.base

    def role(self) -> str:
        return "Employee"

@dataclass
class Director(Employee):
    ped:int
    mgmt:int

    def calc(self) -> float:
        return self.base*(self.ped/50)+self.mgmt*500

    def role(self) -> str:
        return "Директор"

@dataclass
class Teacher(Employee):
    ped:int

    def calc(self) -> float:
        return self.base*(self.ped/30)

    def role(self) -> str:
        return "Вчитель"

@dataclass
class Guard(Employee):
    exp:int

    def calc(self) -> float:
        return self.base+self.exp*250

    def role(self) -> str:
        return "Охоронець"
    
#завантаження файлів .csv
def load_staff(filename:str = "staff.csv") -> List[Employee]:
    staff:List[Employee] = []

    with open(filename,encoding="utf-8") as f:
        reader = csv.DictReader(f,delimiter=";")

        for r in reader:
            role = r["role"]

            if role == "Director":
                staff.append(Director(
                    id=int(r["id"]),
                    name=r["full_name"],
                    base=float(r["base"]),
                    ped=int(r["ped"]),
                    mgmt=int(r["mgmt"])
                ))

            elif role == "Teacher":
                staff.append(Teacher(
                    id=int(r["id"]),
                    name=r["full_name"],
                    base=float(r["base"]),
                    ped=int(r["ped"])
                ))

            elif role == "Guard":
                staff.append(Guard(
                    id = int(r["id"]),
                    name = r["full_name"],
                    base = float(r["base"]),
                    exp = int(r["exp"])
                ))
    return staff

#вивід статистики
def print_staff(staff:List[Employee]) -> None:
    print("\nПрацівники:")
    for s in staff:
        print(f"{s.id}{s.name}—{s.role()}(Базова:{s.base})")

def print_salaries(staff: List[Employee]) -> None:
    print("\nПораховані зарплати:")
    for s in staff:
        print(f"{s.id}. {s.name}—{s.role()}={s.calc():.2f}грн")

def print_statistics(staff: List[Employee]) -> None:
    salaries = [s.calc() for s in staff]

    print("\nСтатистика:")
    print(f"Загальна кількість працівників: {len(staff)}")
    print(f"Середня зарплата: {sum(salaries) / len(salaries):.2f}")
    print(f"Макс зарплата: {max(salaries):.2f}")
    print(f"Мін зарплата: {min(salaries):.2f}")

#програма завантаження
def main():
    staff = load_staff()
    print_staff(staff)
    print_salaries(staff)
    print_statistics(staff)

if __name__ == "__main__":
    main()