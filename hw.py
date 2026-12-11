import random
from typing import Any
from faker import Faker

fake = Faker()


def generate_student(student_id: int) -> dict[str, Any]:
  return {
      "ID": student_id,
      "first_name": fake.first_name(),
      "last_name": fake.last_name(),
      "age": random.randint(18, 80),
  }


def generate_students(count: int) -> list[dict[str, Any]]:
  return [generate_student(i) for i in range(1, count + 1)]


# Runs automatically from top to bottom
students_list = generate_students(3)
for student in students_list:
  print(student)
