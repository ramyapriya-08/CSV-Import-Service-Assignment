from sqlalchemy import Column, Integer, String, Numeric
from app.core.database import Base


class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    employee_id = Column(String(50), index=True)
    name = Column(String(100))
    email = Column(String(150))
    department = Column(String(100))
    salary = Column(Numeric)
