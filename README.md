# Task Manager API

A Django REST Framework API for managing tasks and categories with JWT authentication.

## 🚀 Features
- JWT Authentication (Register/Login)
- Task CRUD operations
- Category management
- User-specific data isolation
- API versioning

## 📋 API Endpoints

### Authentication
- `POST /api/v1/auth/register/` - User registration
- `POST /api/v1/auth/login/` - User login
- `GET /api/v1/auth/profile/` - Get user profile

### Categories
- `GET /api/v1/categories/` - List categories
- `POST /api/v1/categories/` - Create category

### Tasks
- `GET /api/v1/tasks/` - List tasks
- `POST /api/v1/tasks/` - Create task
- `PATCH /api/v1/tasks/{id}/complete/` - Mark task complete

## 🛠️ Setup Instructions

1. **Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/task-manager-api.git
cd task-manager-api

2. **Create virtual environment**

bashpython -m venv task_manager_env
task_manager_env\Scripts\activate  # Windows

3. **Install dependencies**

bashpip install -r requirements.txt

4. **Run migrations**

bashpython manage.py migrate

5. **Create superuser**

bashpython manage.py createsuperuser

6. **Run server**

bashpython manage.py runserver
🧪 **Testing the API**

Register a user: POST http://127.0.0.1:8000/api/v1/auth/register/
Login: POST http://127.0.0.1:8000/api/v1/auth/login/
Use the access token for protected endpoints

💻 **Technology Stack**

Django 4.2
Django REST Framework 3.14
JWT Authentication
SQLite Database

📧 **Contact**
[Soyam Shubham Swain] - [soyamshubhamswain@gmail.com]