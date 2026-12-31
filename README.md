# CareerConnect – Job Portal

CareerConnect is a web-based job portal developed using Python and Django. It connects job seekers with recruiters through a platform where candidates can explore job opportunities and apply for jobs, while recruiters can publish and manage job listings and review applications.

## Features

### Candidate Module

- Candidate registration and login.
- Candidate dashboard.
- Browse available job listings.
- View job details.
- Apply for jobs.
- Upload resumes while applying.
- View submitted applications and application statuses.
- Manage candidate profile.
- Password reset functionality.

### Recruiter Module

- Recruiter registration and login.
- Recruiter dashboard.
- Post new job opportunities.
- Edit and delete job listings.
- Manage posted jobs.
- View candidate applications.
- Update application statuses.
- Manage company profile.

### Security and Validation

- User authentication.
- Role-based access for candidates and recruiters.
- Password strength validation.
- Duplicate email validation.
- Required-field validation for job forms.
- Protected resume downloads.
- Environment-based secret key configuration.

## Technologies Used

- **Backend:** Python, Django
- **Frontend:** HTML, CSS
- **Database:** SQLite
- **Version Control:** Git and GitHub

## Project Screenshots

### 1. Home Page

![CareerConnect Home Page](screenshots/home.png)

### 2. Candidate Login

![Candidate Login](screenshots/candidate-login.png)

### 3. Candidate Dashboard

![Candidate Dashboard](screenshots/candidate-dashboard.png)

### 4. Available Job Listings

![Available Job Listings](screenshots/job-listings.png)

### 5. Recruiter – Manage Jobs

![Recruiter Manage Jobs](screenshots/recruiter-manage-jobs.png)

## Project Structure

```text
job-portal/
├── candidates/
├── recruiters/
├── jobs/
├── config/
├── media/
├── screenshots/
├── .env
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

## Installation and Setup

Follow these steps to run CareerConnect locally.

### 1. Clone the Repository

```bash
git clone https://github.com/Jagareddy07/CareerConnect-Job-Portal.git
```

### 2. Navigate to the Project Folder

```bash
cd CareerConnect-Job-Portal
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project root directory and add your Django secret key:

```env
SECRET_KEY=your_secret_key_here
```

Use your own secure secret key. Do not upload the `.env` file to GitHub.

### 7. Apply Database Migrations

```bash
python manage.py migrate
```

### 8. Check the Project Configuration

```bash
python manage.py check
```

### 9. Start the Development Server

```bash
python manage.py runserver
```

Open the application in your browser:

http://127.0.0.1:8000/

## Future Improvements

- Email notifications for application updates.
- Advanced job search and filtering.
- Improved responsive design.
- Recruiter and candidate analytics.

## Author

**Jaga Reddy**

GitHub: [Jagareddy07](https://github.com/Jagareddy07)

## License

This project is developed for educational and portfolio purposes.
