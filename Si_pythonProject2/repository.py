from db import get_session, engine, Base
from models import Employee

# -----------------------------
# Table Creation
# -----------------------------
def create_tables():
    Base.metadata.create_all(bind=engine)

# -----------------------------
# CRUD Operations
# -----------------------------
def add_employee(name: str, email: str, department: str):
    session = get_session()
    try:
        emp = Employee(name=name, email=email, department=department)
        session.add(emp)
        session.commit()
        session.refresh(emp)   # keep values accessible after commit
        return emp
    finally:
        session.close()

def get_employee_by_name(name: str):
    session = get_session()
    try:
        emp = session.query(Employee).filter_by(name=name).first()
        if emp:
            session.expunge(emp)  # detach safely
        return emp
    finally:
        session.close()

def update_employee_department(emp_id: int, new_department: str):
    session = get_session()
    try:
        emp = session.get(Employee, emp_id)
        if emp:
            emp.department = new_department
            session.commit()
            session.refresh(emp)
            session.expunge(emp)
            return emp
        return None
    finally:
        session.close()

def delete_employee(emp_id: int):
    session = get_session()
    try:
        emp = session.get(Employee, emp_id)
        if emp:
            session.delete(emp)
            session.commit()
            return True
        return False
    finally:
        session.close()