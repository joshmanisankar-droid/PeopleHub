# 🚀 PeopleHub

A RESTful Employee Management System built with **Flask** following best backend development practices.

PeopleHub provides secure user authentication, role-based authorization, employee management, database migrations, logging, and automated testing.

---

## 📌 Features

- 🔐 JWT Authentication
- 👥 Role-Based Access Control (RBAC)
- 🧑 Employee CRUD Operations
- ✅ Request Validation
- 🔍 Employee Search
- 📄 Pagination
- 🔃 Sorting
- 🎯 Filtering
- 📝 Centralized Error Handling
- 📊 Request Logging
- 🗄️ SQLite Database
- 🔄 Flask-Migrate (Alembic)
- 🧪 Automated Testing with Pytest

---

# 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Flask | Web Framework |
| SQLAlchemy | ORM |
| Flask-JWT-Extended | Authentication |
| Marshmallow | Validation |
| Flask-Migrate | Database Migrations |
| SQLite | Database |
| bcrypt | Password Hashing |
| Pytest | Testing |

---

# 📂 Project Structure

```
PeopleHub/
│
├── app/
│   ├── models/
│   ├── routes/
│   ├── services/
│   ├── schemas/
│   ├── utils/
│   ├── extensions.py
│   ├── config.py
│   └── __init__.py
│
├── migrations/
├── tests/
├── requirements.txt
├── run.py
└── README.md
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/PeopleHub.git

cd PeopleHub
```

## Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run the Application

```bash
python run.py
```

Application runs on:

```
http://127.0.0.1:5000
```

---

# 🔄 Database Migrations

Initialize migrations (first time only)

```bash
python -m flask db init
```

Create a migration

```bash
python -m flask db migrate -m "Initial migration"
```

Apply migration

```bash
python -m flask db upgrade
```

---

# 🔐 Authentication

PeopleHub uses **JWT Authentication**.

Login returns an Access Token.

Include it in every protected request.

```
Authorization: Bearer <your_access_token>
```

---

# 📌 API Endpoints

## Main

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/api/v1/` | Home |
| GET | `/api/v1/health` | Health Check |

---

## Authentication

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | `/api/v1/auth/register` | Register User |
| POST | `/api/v1/auth/login` | Login |
| GET | `/api/v1/auth/me` | Current User |

---

## Employees

| Method | Endpoint |
|---------|----------|
| GET | `/api/v1/employees/` |
| GET | `/api/v1/employees/<id>` |
| POST | `/api/v1/employees/` |
| PUT | `/api/v1/employees/<id>` |
| DELETE | `/api/v1/employees/<id>` |

---

# 🧪 Running Tests

Run all tests

```bash
python -m pytest -v
```

Example Output

```
=============================
5 passed in 0.92s
=============================
```

---

# 🔒 Security

- Passwords are hashed using **bcrypt**
- JWT Authentication
- Protected API Endpoints
- Role-Based Authorization
- Input Validation

---

# 📚 Learning Outcomes

This project helped reinforce concepts such as:

- Flask Application Factory
- Blueprints
- SQLAlchemy ORM
- REST API Design
- JWT Authentication
- Role-Based Access Control
- Database Migrations
- Logging
- Automated Testing
- Backend Project Structure

---

# 🚀 Future Improvements

- PostgreSQL Support
- Docker Deployment
- CI/CD Pipeline
- API Documentation (Swagger/OpenAPI)
- Caching with Redis
- Rate Limiting
- Email Verification

---

# 👨‍💻 Author

**Josh Mani Sankar**

Mechanical Engineering Undergraduate  
National Institute of Technology Warangal (NITW)

GitHub: https://github.com/yourusername

---

# ⭐ Acknowledgements

Built as a backend learning project to explore Flask development, REST APIs, authentication, database management, and testing using modern Python tools.