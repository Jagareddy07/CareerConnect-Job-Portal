
import re
from functools import wraps

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.validators import URLValidator
from django.core.exceptions import ValidationError

from .models import Recruiter
from jobs.models import Job, JobApplication


# Check recruiter access
def recruiter_required(view_func):

    @login_required(login_url='/recruiters/login/')
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):

        recruiter = Recruiter.objects.filter(
            user=request.user
        ).first()

        if not recruiter:
            messages.error(request, 'Recruiter access required.')
            return redirect('recruiter_login')

        return view_func(request, *args, **kwargs)

    return wrapper


# Recruiter Registration
def recruiter_register(request):

    if request.method == 'POST':

        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        company_name = request.POST.get('company_name', '').strip()
        company_website = request.POST.get('company_website', '').strip()
        company_location = request.POST.get('company_location', '').strip()
        phone = request.POST.get('phone', '').strip()

        if not all([
            username, email, password,
            company_name, company_location, phone
        ]):
            messages.error(request, 'Please fill in all required fields.')

        elif User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')

        elif User.objects.filter(email__iexact=email).exists():
            messages.error(request, 'Email address already registered.')

        elif len(password) < 8:
            messages.error(
                request,
                'Password must contain at least 8 characters.'
            )

        elif not re.search(r'[A-Z]', password):
            messages.error(
                request,
                'Password must contain at least one uppercase letter.'
            )

        elif not re.search(r'[a-z]', password):
            messages.error(
                request,
                'Password must contain at least one lowercase letter.'
            )

        elif not re.search(r'[0-9]', password):
            messages.error(
                request,
                'Password must contain at least one number.'
            )

        elif not re.search(r'[^A-Za-z0-9]', password):
            messages.error(
                request,
                'Password must contain at least one special character.'
            )

        else:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password
            )

            Recruiter.objects.create(
                user=user,
                company_name=company_name,
                company_website=company_website,
                company_location=company_location,
                phone=phone
            )

            messages.success(
                request,
                'Recruiter registration successful! Please login.'
            )

            return redirect('recruiter_login')

    return render(request, 'recruiters/register.html')


# Recruiter Login
def recruiter_login(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            if Recruiter.objects.filter(user=user).exists():

                login(request, user)

                messages.success(request, 'Login successful!')

                return redirect('recruiter_dashboard')

            else:
                messages.error(
                    request,
                    'This account is not registered as a recruiter.'
                )

        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'recruiters/login.html')


# Recruiter Dashboard
@recruiter_required
def recruiter_dashboard(request):

    recruiter = Recruiter.objects.get(user=request.user)

    return render(request, 'recruiters/dashboard.html', {
        'recruiter': recruiter
    })


# Post a Job
@recruiter_required
def post_job(request):

    recruiter = Recruiter.objects.get(user=request.user)

    if request.method == 'POST':

        title = request.POST.get('title', '').strip()
        location = request.POST.get('location', '').strip()
        description = request.POST.get('description', '').strip()
        requirements = request.POST.get('requirements', '').strip()
        salary = request.POST.get('salary', '').strip()
        job_type = request.POST.get('job_type', '').strip()

        if not all([
            title, location, description,
            requirements, job_type
        ]):
            messages.error(request, 'Please fill in all required fields.')

        else:
            Job.objects.create(
                recruiter=recruiter,
                title=title,
                company_name=recruiter.company_name,
                location=location,
                description=description,
                requirements=requirements,
                salary=salary,
                job_type=job_type
            )

            messages.success(request, 'Job posted successfully!')
            return redirect('recruiter_dashboard')

    return render(request, 'recruiters/post_job.html')


# View My Posted Jobs
@recruiter_required
def manage_jobs(request):

    recruiter = Recruiter.objects.get(user=request.user)

    jobs = Job.objects.filter(
        recruiter=recruiter
    ).order_by('-created_at')

    return render(request, 'recruiters/manage_jobs.html', {
        'jobs': jobs
    })


# View Applications Received
@recruiter_required
def recruiter_applications(request):

    recruiter = Recruiter.objects.get(user=request.user)

    applications = JobApplication.objects.filter(
        job__recruiter=recruiter
    ).select_related(
        'candidate', 'job'
    ).order_by('-applied_at')

    return render(request, 'recruiters/applications.html', {
        'applications': applications
    })


# Edit Posted Job
@recruiter_required
def edit_job(request, job_id):

    recruiter = Recruiter.objects.get(user=request.user)

    job = get_object_or_404(
        Job,
        id=job_id,
        recruiter=recruiter
    )

    if request.method == 'POST':

        title = request.POST.get('title', '').strip()
        location = request.POST.get('location', '').strip()
        description = request.POST.get('description', '').strip()
        requirements = request.POST.get('requirements', '').strip()
        salary = request.POST.get('salary', '').strip()
        job_type = request.POST.get('job_type', '').strip()

        if not all([
            title, location, description,
            requirements, job_type
        ]):
            messages.error(request, 'Please fill in all required fields.')

        else:
            job.title = title
            job.location = location
            job.description = description
            job.requirements = requirements
            job.salary = salary
            job.job_type = job_type

            job.save()

            messages.success(request, 'Job updated successfully!')

            return redirect('manage_jobs')

    return render(request, 'recruiters/edit_job.html', {
        'job': job
    })


# Delete Posted Job
@recruiter_required
def delete_job(request, job_id):

    recruiter = Recruiter.objects.get(user=request.user)

    job = get_object_or_404(
        Job,
        id=job_id,
        recruiter=recruiter
    )

    if request.method == 'POST':

        job.delete()

        messages.success(request, 'Job deleted successfully!')

        return redirect('manage_jobs')

    return redirect('manage_jobs')


# Recruiter Logout
@recruiter_required
def recruiter_logout(request):

    if request.method == 'POST':

        logout(request)

        messages.success(request, 'You have logged out successfully!')

        return redirect('recruiter_login')

    return redirect('recruiter_dashboard')


# Accept or Reject Application
@recruiter_required
def update_application_status(request, application_id):

    if request.method == 'POST':

        recruiter = Recruiter.objects.get(user=request.user)

        application = get_object_or_404(
            JobApplication,
            id=application_id,
            job__recruiter=recruiter
        )

        new_status = request.POST.get('status')

        if new_status in ['ACCEPTED', 'REJECTED']:

            application.status = new_status
            application.save()

            messages.success(
                request,
                f'Application {new_status.lower()} successfully!'
            )

        else:
            messages.error(request, 'Invalid application status.')

    return redirect('recruiter_applications')


# Company Profile Management
@recruiter_required
def company_profile(request):

    recruiter = Recruiter.objects.get(user=request.user)

    if request.method == 'POST':

        company_name = request.POST.get('company_name', '').strip()
        company_website = request.POST.get('company_website', '').strip()
        company_location = request.POST.get('company_location', '').strip()
        phone = request.POST.get('phone', '').strip()

        if not all([company_name, company_location, phone]):

            messages.error(
                request,
                'Please fill in all required fields.'
            )

        else:

            if company_website:
                try:
                    URLValidator()(company_website)

                except ValidationError:
                    messages.error(
                        request,
                        'Please enter a valid company website URL.'
                    )

                    return render(
                        request,
                        'recruiters/company_profile.html',
                        {'recruiter': recruiter}
                    )

            recruiter.company_name = company_name
            recruiter.company_website = company_website
            recruiter.company_location = company_location
            recruiter.phone = phone

            recruiter.save()

            messages.success(
                request,
                'Company profile updated successfully!'
            )

            return redirect('company_profile')

    return render(
        request,
        'recruiters/company_profile.html',
        {'recruiter': recruiter}
    )
