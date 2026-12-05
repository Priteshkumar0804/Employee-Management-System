# Employee Management System

A Python-based Employee Management System built using **Pydantic V2**. This project demonstrates data validation, model configuration, custom validators, exception handling, and JSON-based data storage.

## Features

- Add new employees
- View all employees
- Search employees by ID
- Prevent duplicate employee IDs
- Validate employee information using Pydantic
- Store employee records in a JSON file
- Load saved employee records when the application starts
- Handle invalid inputs and validation errors

## Technologies Used

- Python
- Pydantic V2
- JSON

## Project Structure

```text
Employee_Management_System/
│
├── images/
│   └── pydantic-cheat-sheet.png
│
├── main.py
├── employees.json
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Priteshkumar0804/Employee-Management-System.git
```

### 2. Navigate to the project directory

```bash
cd Employee-Management-System
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python main.py
```

## Employee Data Validation

The application uses a Pydantic `Employee` model to validate employee information.

| Field | Validation |
|---|---|
| employee_id | Must be a positive integer |
| name | 3–50 characters; letters and spaces only |
| age | Between 18 and 60 |
| department | Defaults to IT |
| salary | Must be greater than 0 |
| email | Optional field |

## Pydantic Concepts Implemented

- `BaseModel` – Defines the Employee data model.
- `Field()` – Applies validation constraints.
- `ConfigDict` – Configures model behaviour, including rejecting extra fields.
- `field_validator` – Implements custom validation.
- `model_dump()` – Converts model data into a Python dictionary.
- `model_validate()` – Validates data loaded from JSON.
- `ValidationError` – Handles invalid input data.

## Application Menu

The application provides the following options:

1. Add Employee
2. View Employees
3. Search Employee
4. Exit

## Data Storage

Employee records are stored in `employees.json`.

The application saves employee information and loads existing records when restarted, allowing data to persist between executions.

## Pydantic Cheat Sheet

A one-page visual reference covering important Pydantic V2 concepts used in this project.

![Pydantic Cheat Sheet](images/pydantic-cheat-sheet.png)

## Learning Outcomes

Through this project, I practised:

- Building Python applications using object-oriented concepts
- Implementing data validation with Pydantic V2
- Applying built-in and custom validation rules
- Handling exceptions and invalid inputs
- Working with JSON files for persistent storage
- Organising and maintaining a GitHub project

## Author

**Pritesh Kumar**

GitHub: [Priteshkumar0804](https://github.com/Priteshkumar0804)