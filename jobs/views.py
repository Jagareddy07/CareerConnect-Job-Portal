
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import FileResponse, HttpResponseForbidden
from django.utils.text import get_valid_filename

from .models import Job, JobApplication
from recruiters.models import Recruiter


# Homepage
def home(request):

    jobs = Job.objects.filter(
        is_active=True
    ).order_by('-created_at')

    return render(request, 'jobs/home.html', {
        'jobs': jobs
    })


# Browse All Available Jobs
def browse_jobs(request):

    jobs = Job.objects.filter(
        is_active=True
    ).order_by('-created_at')

    return render(request, 'jobs/browse_jobs.html', {
        'jobs': jobs
    })


# Job Details Page
def job_detail(request, job_id):

    job = get_object_or_404(
        Job,
        id=job_id,
        is_active=True
    )

    return render(request, 'jobs/job_detail.html', {
        'job': job
    })


# Apply for a Job
@login_required(login_url='/candidates/login/')
def apply_job(request, job_id):

    job = get_object_or_404(
        Job,
        id=job_id,
        is_active=True
    )

    if JobApplication.objects.filter(
        candidate=request.user,
        job=job
    ).exists():

        messages.info(
            request,
            'You have already applied for this job.'
        )

        return redirect('job_detail', job_id=job.id)

    if request.method == 'POST':

        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        location = request.POST.get('location')
        resume = request.FILES.get('resume')
        cover_letter = request.POST.get('cover_letter')

        if not all([
            full_name, email, phone,
            location, resume, cover_letter
        ]):

            messages.error(request, 'Please fill in all fields.')

            return render(request, 'jobs/application_form.html', {
                'job': job
            })

        if not resume.name.lower().endswith('.pdf'):

            messages.error(request, 'Please upload a PDF resume.')

            return render(request, 'jobs/application_form.html', {
                'job': job
            })

        JobApplication.objects.create(
            candidate=request.user,
            job=job,
            full_name=full_name,
            email=email,
            phone=phone,
            location=location,
            resume=resume,
            cover_letter=cover_letter
        )

        messages.success(
            request,
            'Your job application was submitted successfully!'
        )

        return redirect('job_detail', job_id=job.id)

    return render(request, 'jobs/application_form.html', {
        'job': job
    })


# Protected Resume Download
@login_required(login_url='/candidates/login/')
def download_application_resume(request, application_id):

    application = get_object_or_404(
        JobApplication,
        id=application_id
    )

    # Check whether the logged-in user is the candidate.
    is_candidate_owner = (
        application.candidate_id == request.user.id
    )

    # Check whether the logged-in user owns the recruiter's job.
    is_authorized_recruiter = Recruiter.objects.filter(
        user=request.user,
        jobs=application.job
    ).exists()

    if not is_candidate_owner and not is_authorized_recruiter:
        return HttpResponseForbidden(
            'You are not authorized to access this resume.'
        )

    if not application.resume:
        return get_object_or_404(
            JobApplication.objects.none(),
            id=application_id
        )

    filename = get_valid_filename(
        application.resume.name.split('/')[-1]
    )

    return FileResponse(
        application.resume.open('rb'),
        as_attachment=True,
        filename=filename,
        content_type='application/pdf'
    )
