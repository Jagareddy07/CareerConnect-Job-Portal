
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # Homepage and Jobs
    path('', include('jobs.urls')),

    # Candidate Module
    path('candidates/', include('candidates.urls')),

    # Recruiter Module
    path('recruiters/', include('recruiters.urls')),

    # Forgot Password
    path(
        'candidates/password-reset/',
        auth_views.PasswordResetView.as_view(
            template_name='candidates/password_reset.html'
        ),
        name='password_reset'
    ),

    path(
        'candidates/password-reset/done/',
        auth_views.PasswordResetDoneView.as_view(
            template_name='candidates/password_reset_done.html'
        ),
        name='password_reset_done'
    ),

    path(
        'candidates/reset/<uidb64>/<token>/',
        auth_views.PasswordResetConfirmView.as_view(
            template_name='candidates/password_reset_confirm.html'
        ),
        name='password_reset_confirm'
    ),

    path(
        'candidates/reset/done/',
        auth_views.PasswordResetCompleteView.as_view(
            template_name='candidates/password_reset_complete.html'
        ),
        name='password_reset_complete'
    ),
]

# Serve uploaded media files during development
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
