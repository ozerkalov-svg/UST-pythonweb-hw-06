from datetime import date
from faker import Faker
from database import SessionLocal
from models import Group, Teacher, Subject, Student, Grade

fake = Faker("uk_UA")

GROUPS_COUNT = 3
TEACHERS_COUNT = fake.random_int(min=3, max=5)
SUBJECTS_COUNT = fake.random_int(min=5, max=8)
STUDENTS_COUNT = fake.random_int(min=30, max=50)
MIN_GRADES_PER_STUDENT = 10
MAX_GRADES_PER_STUDENT = 20

SUBJECT_NAMES = [
    "Математика для програмістів",
    "Теорія ймовірностей",
    "Комп'ютерна графіка",
    "Python для веб-розробки",
    "Англійська для IT",
    "Розподілені системи",
    "Безпека інформаційних систем",
    "Машинне навчання",
]


def seed():
    session = SessionLocal()
    try:
        # Groups
        groups = []
        for i in range(1, GROUPS_COUNT + 1):
           group = Group(name=f"{fake.bothify(text='??-##')}")
           session.add(group)
           groups.append(group)
        session.flush()

        # Teachers
        teachers = []
        for _ in range(TEACHERS_COUNT):
            teacher = Teacher(
                first_name=fake.first_name(),
                last_name=fake.last_name(),
            )
            session.add(teacher)
            teachers.append(teacher)
        session.flush()

        # Subjects
        subjects = []
        chosen_names = fake.random_elements(elements=SUBJECT_NAMES, length=SUBJECTS_COUNT, unique=True)
        for name in chosen_names:
            subject = Subject(
                name=name,
                teacher_id=fake.random_element(elements=teachers).id,
            )
            session.add(subject)
            subjects.append(subject)
        session.flush()

        # Students
        students = []
        for _ in range(STUDENTS_COUNT):
            student = Student(
                first_name=fake.first_name(),
                last_name=fake.last_name(),
                group_id=fake.random_element(elements=groups).id,
            )
            session.add(student)
            students.append(student)
        session.flush()

        # Grades
        for student in students:
            num_grades = fake.random_int(min=MIN_GRADES_PER_STUDENT, max=MAX_GRADES_PER_STUDENT)
            for _ in range(num_grades):
                subject = fake.random_element(elements=subjects)
                grade_value = fake.random_int(min=60, max=100)
                received = fake.date_between(start_date=date(2025, 10, 1), end_date='today')
                grade = Grade(
                    student_id=student.id,
                    subject_id=subject.id,
                    grade=grade_value,
                    date_received=received,
                )
                session.add(grade)

        session.commit()
        print("✅ База даних успішно заповнена!")
        print(f"Групи: {GROUPS_COUNT}")
        print(f"Викладачі: {TEACHERS_COUNT}")
        print(f"Предмети: {SUBJECTS_COUNT}")
        print(f"Студенти: {STUDENTS_COUNT}")
    except Exception as e:
        session.rollback()
        print(f"❌ Помилка: {e}")
        raise
    finally:
        session.close()


if __name__ == "__main__":
    seed()
