
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('browse-jobs/', views.browse_jobs, name='browse_jobs'),

    path('job/<int:job_id>/', views.job_detail, name='job_detail'),

    path('job/<int:job_id>/apply/', views.apply_job, name='apply_job'),

    path(
        'application/<int:application_id>/resume/',
        views.download_application_resume,
        name='download_application_resume'
    ),
]
