
import json
import os
from pydantic import BaseModel, Field, ConfigDict, field_validator
from typing import Optional


class Employee(BaseModel):

    model_config = ConfigDict(extra="forbid")

    employee_id: int
    name: str = Field(min_length=3, max_length=50)
    age: int = Field(ge=18, le=60)
    department: str = "IT"
    salary: float = Field(gt=0)
    email: Optional[str] = None

    @field_validator("name")
    @classmethod
    def validate_name(cls, value):
        value = value.strip()

        if not value.replace(" ", "").isalpha():
            raise ValueError("Name must contain only letters")

        return value

    @field_validator("employee_id")
    @classmethod
    def validate_employee_id(cls, value):

        if value <= 0:
            raise ValueError("Employee ID must be positive")

        return value


employees = []


def save_employees():

    employee_data = [
        employee.model_dump()
        for employee in employees
    ]

    with open("employees.json", "w") as file:
        json.dump(employee_data, file, indent=4)

    print("\nEmployee records saved successfully!")


def load_employees():

    if os.path.exists("employees.json"):

        try:
            with open("employees.json", "r") as file:
                employee_data = json.load(file)

            for data in employee_data:
                employee = Employee.model_validate(data)
                employees.append(employee)

            print("Employee records loaded successfully!")

        except (json.JSONDecodeError, ValueError) as e:
            print("Error loading employee records:", e)


def add_employee():

    try:
        print("\n--- Add New Employee ---")

        employee_id = int(input("Enter Employee ID: "))

        for employee in employees:
            if employee.employee_id == employee_id:
                print("\nEmployee ID already exists!")
                return

        name = input("Enter Employee Name: ")
        age = int(input("Enter Age: "))
        department = input("Enter Department: ")
        salary = float(input("Enter Salary: "))
        email = input("Enter Email (optional): ")

        employee = Employee(
            employee_id=employee_id,
            name=name,
            age=age,
            department=department or "IT",
            salary=salary,
            email=email or None
        )

        employees.append(employee)
        save_employees()

        print("\nEmployee registered successfully!")
        print(employee)

    except ValueError as e:
        print("\nInvalid input:", e)

    except Exception as e:
        print("\nRegistration failed:", e)


def view_employees():

    print("\n--- Employee Records ---")

    if not employees:
        print("No employees registered yet.")
        return

    for employee in employees:
        print("-------------------------")
        print("Employee ID:", employee.employee_id)
        print("Name:", employee.name)
        print("Age:", employee.age)
        print("Department:", employee.department)
        print("Salary:", employee.salary)
        print("Email:", employee.email)


def search_employee():

    print("\n--- Search Employee ---")

    try:
        employee_id = int(input("Enter Employee ID to search: "))

        for employee in employees:

            if employee.employee_id == employee_id:

                print("\nEmployee Found!")
                print("Employee ID:", employee.employee_id)
                print("Name:", employee.name)
                print("Age:", employee.age)
                print("Department:", employee.department)
                print("Salary:", employee.salary)
                print("Email:", employee.email)

                return

        print("\nEmployee not found.")

    except ValueError:
        print("\nPlease enter a valid numeric Employee ID.")


# Main program execution

def main():

    load_employees()

    while True:

        print("\n========== EMPLOYEE MANAGEMENT SYSTEM ==========")
        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search Employee")
        print("4. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_employee()

        elif choice == "2":
            view_employees()

        elif choice == "3":
            search_employee()

        elif choice == "4":
            print("\nThank you for using Employee Management System!")
            break

        else:
            print("\nInvalid choice! Please select 1 to 4.")


if __name__ == "__main__":
    main()
