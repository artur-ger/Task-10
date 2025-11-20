from sqlalchemy import create_engine, func
from sqlalchemy.orm import sessionmaker
from models import Base, Student
import pandas as pd

class StudentDB:
    def __init__(self, db_url='sqlite:///students.db'):
        self.engine = create_engine(db_url)
        Base.metadata.create_all(self.engine)
        Session = sessionmaker(bind=self.engine)
        self.session = Session()

    def insert_data_from_csv(self, csv_file_path):
        df = pd.read_csv(csv_file_path)
        for _, row in df.iterrows():
            student = Student(
                last_name=row['Фамилия'],
                first_name=row['Имя'],
                faculty=row['Факультет'],
                subject=row['Курс'],
                score=row['Оценка']
            )
            self.session.add(student)
        self.session.commit()

    def create_student(self, last_name, first_name, faculty, subject, score):
        student = Student(
            last_name=last_name,
            first_name=first_name,
            faculty=faculty,
            subject=subject,
            score=score
        )
        self.session.add(student)
        self.session.commit()
        return student

    def get_student_by_id(self, student_id):
        return self.session.query(Student).filter(Student.id == student_id).first()

    def get_all_students(self):
        return self.session.query(Student).all()

    def update_student(self, student_id, last_name=None, first_name=None, faculty=None, subject=None, score=None):
        student = self.get_student_by_id(student_id)
        if student:
            if last_name is not None:
                student.last_name = last_name
            if first_name is not None:
                student.first_name = first_name
            if faculty is not None:
                student.faculty = faculty
            if subject is not None:
                student.subject = subject
            if score is not None:
                student.score = score
            self.session.commit()
        return student

    def delete_student(self, student_id):
        student = self.get_student_by_id(student_id)
        if student:
            self.session.delete(student)
            self.session.commit()
            return True
        return False

    def get_students_by_faculty(self, faculty_name):
        return self.session.query(Student).filter(Student.faculty == faculty_name).all()

    def get_unique_subjects(self):
        return [subj[0] for subj in self.session.query(Student.subject).distinct().all()]

    def get_average_score_by_faculty(self, faculty_name):
        result = self.session.query(func.avg(Student.score)).filter(Student.faculty == faculty_name).scalar()
        return round(result, 2) if result else None

    def get_students_low_score_by_subject(self, subject_name):
        return self.session.query(Student).filter(
            Student.subject == subject_name,
            Student.score < 30
        ).all()