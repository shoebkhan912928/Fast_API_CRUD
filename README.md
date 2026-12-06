# 🎓 Student Management System | FastAPI + MySQL + Streamlit

A Student Management System built using **Python FastAPI, MySQL, and Streamlit**. This project demonstrates REST API development, database connectivity, and frontend-backend integration.

The application allows users to perform CRUD (Create, Read, Update, Delete) operations on student records through an interactive Streamlit user interface.

## 🚀 Project Overview

The Student Management System is a Python-based application that manages student information using REST APIs.

FastAPI handles backend operations and communicates with the MySQL database, while Streamlit provides a simple and interactive user interface.

Users can add new students, view all student records, search for students by ID, update existing records, and delete students.

## ✨ Features

- **Add Student:** Add new student records with name, course, and fee.
- **View Students:** Display all students stored in the MySQL database.
- **Get Student by ID:** Retrieve individual student information using their ID.
- **Update Student:** Modify existing student details.
- **Delete Student:** Remove student records from the database.
- **REST API Integration:** Perform database operations through FastAPI endpoints.
- **Data Validation:** Validate incoming data using Pydantic.
- **Interactive UI:** Manage student records through a Streamlit frontend.
- **MySQL Database:** Store and manage student information persistently.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| FastAPI | REST API development |
| MySQL | Relational database |
| MySQL Connector | Python-MySQL connectivity |
| Pydantic | Request data validation |
| Streamlit | Frontend user interface |
| Requests | HTTP communication between Streamlit and FastAPI |
| Uvicorn | ASGI server |

## 📂 Project Structure

```text
Fast_API/
│
├── main.py
│
├── student_repo.py
│
├── courses_service.py
│
├── frontend.py
│
├── .gitignore
│
└── README.md
```

**File Description:**

- `main.py` – Contains FastAPI application and REST API endpoints.
- `student_repo.py` – Contains MySQL database connection and CRUD operations.
- `courses_service.py` – Contains course-related data.
- `frontend.py` – Contains the Streamlit user interface.
- `README.md` – Project documentation.

## 🗄️ Database Configuration

This project uses MySQL as its database.

**Database Name:**

```sql
ashokit
```

**Table Name:**

```sql
students
```

**Create Database:**

```sql
CREATE DATABASE ashokit;
```

**Create Students Table:**

```sql
USE ashokit;

CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    course VARCHAR(100) NOT NULL,
    fee INT NOT NULL
);
```

**Sample Data:**

```sql
INSERT INTO students (name, course, fee)
VALUES
('Shoeb', 'Python', 15000),
('Rahul', 'Java', 12000),
('Amit', 'FastAPI', 18000);
```

**Note:** Configure your MySQL username, password, host, and database name in your database connection file. Do not expose database credentials in public repositories.

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/shoebkhan912928/Fast_API_CRUD.git
```

### 2. Navigate to the Project Directory

```bash
cd Fast_API_CRUD
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate Virtual Environment

For Windows:

```bash
.venv\Scripts\activate
```

### 5. Install Required Dependencies

```bash
pip install "fastapi[standard]" mysql-connector-python streamlit requests
```

### 6. Configure MySQL Database

- Start your MySQL server.
- Create the `ashokit` database.
- Create the `students` table.
- Configure your database connection credentials in `student_repo.py` or your database configuration file.

## ▶️ Running the Application

The application contains two components: FastAPI backend and Streamlit frontend.

Both applications must run simultaneously in separate terminals.

### Step 1: Start FastAPI Backend

Open the first terminal:

```bash
fastapi dev main.py
```

Alternatively:

```bash
uvicorn main:app --reload
```

FastAPI will run at:

```text
http://127.0.0.1:8000
```

### Step 2: Access API Documentation

Open the following URL in your browser:

```text
http://127.0.0.1:8000/docs
```

FastAPI automatically generates interactive Swagger documentation where you can test all REST API endpoints.

### Step 3: Start Streamlit Frontend

Open a second terminal:

```bash
streamlit run frontend.py
```

Streamlit will run at:

```text
http://localhost:8501
```

Open this URL in your browser to access the Student Management System.

## 🔗 REST API Endpoints

All student APIs use the following base URL:

```text
http://127.0.0.1:8000/api
```

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/api/students` | Retrieve all students |
| GET | `/api/students/{student_id}` | Retrieve student by ID |
| POST | `/api/students` | Add a new student |
| PUT | `/api/students/{student_id}/update` | Update student details |
| DELETE | `/api/students/{student_id}/delete` | Delete a student |

### 1. Get All Students

**Method:** GET

```text
/api/students
```

Retrieves all student records from the database.

### 2. Get Student By ID

**Method:** GET

```text
/api/students/1
```

Retrieves student information using a specific student ID.

### 3. Add New Student

**Method:** POST

```text
/api/students
```

Request Body:

```json
{
    "name": "Shoeb",
    "course": "Python",
    "fee": 15000
}
```

### 4. Update Student

**Method:** PUT

```text
/api/students/1/update
```

Request Body:

```json
{
    "name": "Shoeb Khan",
    "course": "FastAPI",
    "fee": 20000
}
```

### 5. Delete Student

**Method:** DELETE

```text
/api/students/1/delete
```

Deletes a student record using the student ID.

## 🔄 Application Workflow

```text
          User
           |
           |
           ▼
    Streamlit Frontend
       (Port 8501)
           |
           |
      HTTP Requests
           |
           ▼
     FastAPI Backend
       (Port 8000)
           |
           |
      API Endpoints
           |
           ▼
      Student Repo
           |
           |
     MySQL Connector
           |
           ▼
      MySQL Database
           |
           ▼
       Students Table
```

## 📚 Concepts Covered

This project demonstrates practical implementation of:

- Python Functions and Modules
- FastAPI Application Development
- REST API Architecture
- HTTP Methods (GET, POST, PUT, DELETE)
- Pydantic Models and Data Validation
- MySQL Database Connectivity
- SQL Queries and CRUD Operations
- API Request and Response Handling
- Streamlit UI Development
- Frontend and Backend Integration
- Virtual Environment Management

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Developing REST APIs using FastAPI.
- Connecting Python applications with MySQL.
- Implementing CRUD operations using SQL queries.
- Validating request data using Pydantic.
- Integrating a Streamlit frontend with FastAPI.
- Organizing backend code into separate modules.
- Testing APIs using Swagger UI.

## 👨‍💻 Author

**Md Shoeb Khan**

GitHub: https://github.com/shoebkhan912928

LinkedIn: https://www.linkedin.com/in/md-shoeb-khan-aa61a728/

---

⭐ If you find this project useful, feel free to explore the repository!