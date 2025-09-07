import random
from faker import Faker
from sqlalchemy.orm import Session
from .db import SessionLocal
from .models import Group, Teacher, Subject, Student, Grade



fake = Faker()

def seed():
    session: Session = SessionLocal()
    try:
        
        groups = [Group(name=n) for n in ["G-101", "G-102", "G-103"]]
        session.add_all(groups)
        session.flush()

        
        teachers = [Teacher(full_name=fake.name()) for _ in range(random.randint(3, 5))]
        session.add_all(teachers)
        session.flush()

        
        subject_names = ["Math", "Physics", "Biology", "Chemistry", "History", "CS", "English", "Philosophy"]
        subjects = []
        for name in random.sample(subject_names, k=random.randint(5, 8)):
            subjects.append(Subject(name=name, teacher_id=random.choice(teachers).id))
        session.add_all(subjects)
        session.flush()

        
        students = []
        for _ in range(random.randint(30, 50)):
            students.append(Student(full_name=fake.name(), group_id=random.choice(groups).id))
        session.add_all(students)
        session.flush()

        
        grades = []
        for st in students:
            
            for sub in subjects:
                for _ in range(random.randint(1, 3)):
                    grades.append(
                        Grade(
                            student_id=st.id,
                            subject_id=sub.id,
                            score=random.randint(50, 100),
                            
                        )
                    )
        session.add_all(grades)

        session.commit()
        print("Seeding done.")
    except Exception as e:
        session.rollback()
        raise
    finally:
        session.close()

if __name__ == "__main__":
    seed()