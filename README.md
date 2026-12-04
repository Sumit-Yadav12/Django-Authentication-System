# Django Authentication System

A web application built with **Python** and **Django** that allows users to register, log in, access a dashboard, and log out.

## Features

- User registration (Signup)
- User login
- User logout
- User dashboard

## Tech Stack

- **Backend:** Python, Django
- **Frontend:** HTML and Django templates
- **Database:** SQLite
- **Version Control:** Git and GitHub

## Project Structure

```text
authentication/
├── authsystem/
├── students/
│   └── templates/
│       └── students/
│           ├── dashboard.html
│           ├── login.html
│           └── signup.html
├── manage.py
├── requirements.txt
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Sumit-Yadav12/Django-Authentication-System.git
cd Django-Authentication-System
```

### 2. Create and activate a virtual environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure the Django secret key

Create a `.env` file in the project root and add your own Django secret key:

```env
DJANGO_SECRET_KEY=your_own_secret_key_here
```

Keep your real `.env` file private. Do not commit it to GitHub.

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Start the development server

```bash
python manage.py runserver
```

Open **http://127.0.0.1:8000/** in your browser.

## Author

**Sumit Yadav**

- GitHub: [Sumit-Yadav12](https://github.com/Sumit-Yadav12)
- LinkedIn: [Sumit Yadav](https://www.linkedin.com/in/sumit-yadav-b3ab13290)

---

This project was built for learning and practicing Django web development.

## Screenshots

### Login Page
![Login Page](screenshots/login.png)

### Signup Page
![Signup Page](screenshots/signup.png)

### Dashboard
![Dashboard](screenshots/dashboard.png)
