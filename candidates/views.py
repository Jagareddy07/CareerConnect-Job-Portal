
import re

from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

from jobs.models import JobApplication


# Candidate Registration
def register_candidate(request):

    if request.method == 'POST':

        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')

        if not username or not email or not password:
            messages.error(request, 'Please fill in all fields.')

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
            User.objects.create_user(
                username=username,
                email=email,
                password=password
            )

            messages.success(request, 'Registration successful!')
            return redirect('register')

    return render(request, 'candidates/register.html')


# Candidate Login
def login_candidate(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            messages.success(request, 'Login successful!')
            return redirect('dashboard')

        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'candidates/login.html')


# Candidate Dashboard
@login_required
def candidate_dashboard(request):

    return render(request, 'candidates/dashboard.html')


# Candidate Profile
@login_required
def candidate_profile(request):

    if request.method == 'POST':

        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        email = request.POST.get('email', '').strip()

        if not email:
            messages.error(request, 'Email address is required.')

        elif User.objects.filter(email__iexact=email).exclude(
            id=request.user.id
        ).exists():
            messages.error(request, 'This email is already in use.')

        else:
            request.user.first_name = first_name
            request.user.last_name = last_name
            request.user.email = email

            request.user.save()

            messages.success(request, 'Profile updated successfully!')
            return redirect('my_profile')

    return render(request, 'candidates/profile.html')


# My Applications
@login_required
def my_applications(request):

    applications = JobApplication.objects.filter(
        candidate=request.user
    ).select_related('job').order_by('-applied_at')

    return render(request, 'candidates/my_applications.html', {
        'applications': applications
    })


# Candidate Logout
@login_required
def logout_candidate(request):

    if request.method == 'POST':
        logout(request)
        messages.success(request, 'You have logged out successfully!')
        return redirect('login')

    return redirect('dashboard')
