# Library Management System

A full-stack Library Management System developed using Python, Django REST Framework, PostgreSQL, and React.js.

The application is designed to manage library users, books, borrowing, returning, reservations, and fines.

## Technologies Used

### Backend
- Python
- Django
- Django REST Framework
- PostgreSQL

### Frontend
- React.js (Planned)

### Tools
- Git and GitHub
- Postman
- VS Code

## Backend Features

### 1. Custom User Management
- Custom User model using Django models.
- Unique username and email.
- Phone number management.
- User roles:
  - Admin
  - Librarian
  - Student

### 2. User Registration
- User registration API.
- Duplicate username validation.
- Duplicate email validation.
- Secure password hashing.

### 3. User Login
- Manual login authentication.
- Username verification.
- Password verification using password hashing.
- Login success and error responses.

## API Endpoints

| HTTP Method | Endpoint | Description |
|---|---|---|
| POST | `/api/register/` | Register a new user |
| POST | `/api/login/` | User login |

## Project Structure

```text
Library_Management_System/
│
├── Backend/
│   └── lmsapiproj/
│       ├── apibackendapp/
│       │   ├── migrations/
│       │   ├── models.py
│       │   ├── serializers.py
│       │   ├── views.py
│       │   ├── urls.py
│       │   └── admin.py
│       │
│       ├── lmsapiproj/
│       │   ├── settings.py
│       │   ├── urls.py
│       │   ├── asgi.py
│       │   └── wsgi.py
│       │
│       ├── manage.py
│       └── requirements.txt
│
├── .gitignore
└── README.md
```

## Backend Setup Instructions

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to Backend

```bash
cd Library_Management_System/Backend/lmsapiproj
```

### Step 3: Create Virtual Environment

```bash
python -m venv myvirtualvenv
```

### Step 4: Activate Virtual Environment

```bash
myvirtualvenv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure PostgreSQL

- Create a PostgreSQL database.
- Configure database settings using your local environment configuration.
- Never upload database passwords or sensitive credentials to GitHub.

### Step 7: Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 8: Run Django Development Server

```bash
python manage.py runserver
```

Backend URL:

```text
http://127.0.0.1:8000/
```

## API Testing

Use Postman to test the backend APIs.

### Registration

```text
POST http://127.0.0.1:8000/api/register/
```

### Login

```text
POST http://127.0.0.1:8000/api/login/
```

## Future Enhancements

- Book Management
- Book Search and Filtering
- Borrowing and Returning Books
- Book Reservations
- Fine Management
- Role-Based Access Control
- Persistent User Authentication
- React Frontend Integration

## Developer

**Malathi Sreekumar**

Project: Library Management System