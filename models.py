from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Student(Base):
    __tablename__ = 'students'

    id = Column(Integer, primary_key=True)
    last_name = Column(String)   # Фамилия
    first_name = Column(String)  # Имя
    faculty = Column(String)     # Факультет
    subject = Column(String)     # Предмет (в CSV он называется "Курс")
    score = Column(Float)        # Оценка

    def __repr__(self):
        return f"<Student({self.last_name} {self.first_name}, {self.faculty}, {self.subject}, {self.score})>"