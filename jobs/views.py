
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Job, JobApplication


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
