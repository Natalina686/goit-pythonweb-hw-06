from sqlalchemy import func, select, desc, distinct
from sqlalchemy.orm import Session
from .db import SessionLocal
from .models import Student, Group, Teacher, Subject, Grade



def select_1(session: Session):
    stmt = (
        select(Student.full_name, func.avg(Grade.score).label("avg_score"))
        .join(Grade, Grade.student_id == Student.id)
        .group_by(Student.id)
        .order_by(desc("avg_score"))
        .limit(5)
    )
    return session.execute(stmt).all()


def select_2(session: Session, subject_name: str):
    stmt = (
        select(Student.full_name, func.avg(Grade.score).label("avg_score"))
        .join(Grade, Grade.student_id == Student.id)
        .join(Subject, Subject.id == Grade.subject_id)
        .where(Subject.name == subject_name)
        .group_by(Student.id)
        .order_by(desc("avg_score"))
        .limit(1)
    )
    return session.execute(stmt).first()


def select_3(session: Session, subject_name: str):
    stmt = (
        select(Group.name, func.avg(Grade.score).label("avg_score"))
        .join(Student, Student.group_id == Group.id)
        .join(Grade, Grade.student_id == Student.id)
        .join(Subject, Subject.id == Grade.subject_id)
        .where(Subject.name == subject_name)
        .group_by(Group.id)
        .order_by(Group.name)
    )
    return session.execute(stmt).all()


def select_4(session: Session):
    stmt = select(func.avg(Grade.score))
    return session.execute(stmt).scalar()


def select_5(session: Session, teacher_name: str):
    stmt = (
        select(Subject.name)
        .join(Teacher, Teacher.id == Subject.teacher_id)
        .where(Teacher.full_name == teacher_name)
        .order_by(Subject.name)
    )
    return [row[0] for row in session.execute(stmt).all()]


def select_6(session: Session, group_name: str):
    stmt = (
        select(Student.full_name)
        .join(Group, Group.id == Student.group_id)
        .where(Group.name == group_name)
        .order_by(Student.full_name)
    )
    return [row[0] for row in session.execute(stmt).all()]


def select_7(session: Session, group_name: str, subject_name: str):
    stmt = (
        select(Student.full_name, Grade.score, Grade.created_at)
        .join(Group, Group.id == Student.group_id)
        .join(Grade, Grade.student_id == Student.id)
        .join(Subject, Subject.id == Grade.subject_id)
        .where(Group.name == group_name, Subject.name == subject_name)
        .order_by(Student.full_name, Grade.created_at)
    )
    return session.execute(stmt).all()


def select_8(session: Session, teacher_name: str):
    stmt = (
        select(func.avg(Grade.score))
        .join(Subject, Subject.id == Grade.subject_id)
        .join(Teacher, Teacher.id == Subject.teacher_id)
        .where(Teacher.full_name == teacher_name)
    )
    return session.execute(stmt).scalar()


def select_9(session: Session, student_name: str):
    stmt = (
        select(distinct(Subject.name))
        .join(Subject, Subject.id == Grade.subject_id)
        .join(Student, Student.id == Grade.student_id)
        .where(Student.full_name == student_name)
        .order_by(Subject.name)
    )
    return [row[0] for row in session.execute(stmt).all()]


def select_10(session: Session, student_name: str, teacher_name: str):
    stmt = (
        select(distinct(Subject.name))
        .join(Subject, Subject.id == Grade.subject_id)
        .join(Student, Student.id == Grade.student_id)
        .join(Teacher, Teacher.id == Subject.teacher_id)
        .where(Student.full_name == student_name, Teacher.full_name == teacher_name)
        .order_by(Subject.name)
    )
    return [row[0] for row in session.execute(stmt).all()]


if __name__ == "__main__":
    with SessionLocal() as s:
        print("TOP-5:", select_1(s))
        print("Average (flow):", select_4(s))
