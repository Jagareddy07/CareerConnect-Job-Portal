# CareerConnect – Job Portal & Recruitment Management System

CareerConnect is a web-based job portal developed using Python and Django. It connects job seekers with recruiters through a platform where candidates can explore job opportunities, submit applications, and track their application status.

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
- Company profile management.
- Post new job opportunities.
- Edit and delete job postings.
- View applications received.
- View candidate details and resumes.
- Accept or reject job applications.

## Technologies Used

- **Backend:** Python, Django
- **Frontend:** HTML, CSS
- **Database:** SQLite
- **Development Tool:** Visual Studio Code
- **Version Control:** Git and GitHub

## Project Structure

```text
job-portal/
│
├── candidates/
├── recruiters/
├── jobs/
├── config/
├── media/
├── manage.py
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate to the project directory:

```bash
cd job-portal
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate the virtual environment on Windows:

```bash
.venv\Scripts\activate
```

5. Install Django:

```bash
pip install django
```

6. Apply database migrations:

```bash
python manage.py migrate
```

7. Start the development server:

```bash
python manage.py runserver
```

8. Open the application:

```text
http://127.0.0.1:8000/
```

## Project Highlights

- Separate authentication and dashboards for candidates and recruiters.
- Resume upload and viewing functionality.
- Application management with status tracking.
- Recruiter-specific job and application management.
- Database-backed job and application records.

## Author

Developed as a Python and Django web development project.
