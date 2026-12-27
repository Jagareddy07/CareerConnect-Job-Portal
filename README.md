# CareerConnect – Job Portal & Recruitment Management System

CareerConnect is a web-based job portal developed using Python and Django. It connects candidates with recruiters through a platform where candidates can explore job opportunities, submit applications, upload resumes, and track application status.

## Features

### Candidate Features
- Candidate registration and login.
- Browse available job opportunities.
- View job descriptions and requirements.
- Apply for jobs with personal details and resume upload.
- Submit cover letters.
- Track application status.
- View accepted and rejected applications.

### Recruiter Features
- Recruiter registration and login.
- Password validation during registration.
- Post new job opportunities with required-field validation.
- Edit and delete job postings.
- View applications received.
- Review candidate details.
- Accept or reject job applications.
- Manage company profile information.

### Security Features
- Protected resume downloads with access restrictions.
- Password strength validation for candidate and recruiter registration.
- Case-insensitive duplicate email checking during registration.
- Required-field validation when posting and editing jobs.
- Environment-based Django secret key configuration.

## Technologies Used

- **Backend:** Python, Django
- **Frontend:** HTML, CSS
- **Database:** SQLite
- **Environment Configuration:** python-dotenv
- **Development Tool:** Visual Studio Code
- **Version Control:** Git and GitHub

## Project Structure

```text
job-portal/
├── candidates/
├── recruiters/
├── jobs/
├── config/
├── media/
├── .env
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Jagareddy07/CareerConnect-Job-Portal.git
```

### 2. Navigate to the project directory

```bash
cd CareerConnect-Job-Portal
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment (Windows)

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install project dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure environment variables

Create a `.env` file in the same directory as `manage.py`.

Add your Django secret key:

```env
SECRET_KEY=your-generated-django-secret-key
```

Generate a secret key using:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Copy the generated key into your `.env` file.

**Important:** Never upload your `.env` file or expose your secret key publicly.

### 7. Apply database migrations

```bash
python manage.py migrate
```

### 8. Start the development server

```bash
python manage.py runserver
```

### 9. Open the application

Visit:

http://127.0.0.1:8000/

## Project Highlights

- Separate candidate and recruiter authentication workflows.
- Job posting and application management.
- Company profile management.
- Resume upload and protected download functionality.
- Application status tracking.
- Password strength and form validation.
- Database-backed job and application records.

## Author

Developed as a Python and Django web development project.