# Library Management System

## Project Overview

The **Library Management System** is a full-stack web application currently under development. The main objective of this project is to simplify library operations by providing a centralized platform to manage users, books, borrowing, and returning activities.

The project is being developed using Python, Django REST Framework, PostgreSQL, and React.

## Technology Stack

**Backend**
- Python
- Django
- Django REST Framework
- PostgreSQL

**Frontend**
- React.js
- JavaScript
- HTML
- CSS

**Tools**
- Git and GitHub
- VS Code
- pgAdmin

## Current Implementation Status

### Completed
- Django project setup
- PostgreSQL database configuration
- Initial custom User model
- User registration serializer
- Password hashing implementation
- Initial login serializer

### Work in Progress
- User registration and login API implementation
- Authentication and authorization
- Role-based access for Admin, Librarian, and Student
- Book management (Add, View, Update, Delete)
- Book search and filtering
- Borrowing and returning functionality
- Reservation and fine management
- React frontend development
- Frontend and backend API integration

## Planned Features

- Secure user authentication
- Role-based dashboards
- Book availability tracking
- Borrowing and return history
- Book reservation
- Fine calculation and management
- User profile management

## Project Structure

```text
Library_Management_System/
│
├── Backend/
│   └── lmsapiproj/
│       ├── apibackendapp/
│       ├── lmsapiproj/
│       └── manage.py
│
└── Frontend/
    └── React application
```

## Installation and Setup

### Backend

```bash
cd Backend/lmsapiproj
python -m venv venv
```

Activate the virtual environment:

**Windows**
```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r ../../requirements.txt
```

Run database migrations:

```bash
python manage.py makemigrations
python manage.py migrate
```

Start the development server:

```bash
python manage.py runserver
```

### Frontend

```bash
cd Frontend
npm install
npm run dev
```

## Development Status

<escape>🚧</escape> **This project is currently under active development.**

The backend setup and initial user-related components have been started. Authentication, book management, library operations, and frontend integration are being implemented progressively.

## Future Improvements

- Improve API security and validation
- Add automated testing
- Enhance frontend user experience
- Deploy the application

## Author

Developed as a learning project to gain practical experience in full-stack web development using Django REST Framework, PostgreSQL, and React.
