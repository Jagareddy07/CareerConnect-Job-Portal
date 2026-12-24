
from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.recruiter_register, name='recruiter_register'),
    path('login/', views.recruiter_login, name='recruiter_login'),
    path('dashboard/', views.recruiter_dashboard, name='recruiter_dashboard'),

    path('company-profile/', views.company_profile, name='company_profile'),

    path('post-job/', views.post_job, name='post_job'),
    path('manage-jobs/', views.manage_jobs, name='manage_jobs'),
    path('applications/', views.recruiter_applications, name='recruiter_applications'),

    path(
        'applications/<int:application_id>/status/',
        views.update_application_status,
        name='update_application_status'
    ),

    path('edit-job/<int:job_id>/', views.edit_job, name='edit_job'),
    path('delete-job/<int:job_id>/', views.delete_job, name='delete_job'),
    path('logout/', views.recruiter_logout, name='recruiter_logout'),
]
