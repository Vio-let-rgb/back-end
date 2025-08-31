from flask import Flask, request, jsonify
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base

app = Flask(__name__)

# =========================
# Database Setup
# =========================
DATABASE_URL = "postgresql+psycopg2://postgres:12345@localhost:5432/test"
# change postgres, root, test according to your db user, password, dbname

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()


# =========================
# Employee Model
# =========================
class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    department = Column(String, nullable=False)


# Create the table in DB (if not exists)
Base.metadata.create_all(bind=engine)


# =========================
# Route - Insert Multiple Employees
# =========================
@app.route("/employees", methods=["POST"])
def create_employees():
    data = request.json
    session = SessionLocal()

    new_employees = []

    # Expecting a list of employees
    if isinstance(data, list):
        for emp in data:
            new_emp = Employee(
                name=emp["name"],
                email=emp["email"],
                department=emp["department"]
            )
            session.add(new_emp)
            new_employees.append(new_emp)
    else:
        return jsonify({"error": "Please send a list of employees"}), 400

    session.commit()

    result = [
        {"id": e.id, "name": e.name, "email": e.email, "department": e.department}
        for e in new_employees
    ]

    session.close()
    return jsonify(result), 201


# =========================
# Run the App
# =========================
if __name__ == "__main__":
    app.run(debug=True)
