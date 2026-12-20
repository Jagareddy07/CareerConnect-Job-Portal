
from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_candidate, name='register'),
    path('login/', views.login_candidate, name='login'),
    path('dashboard/', views.candidate_dashboard, name='dashboard'),
    path('profile/', views.candidate_profile, name='my_profile'),
    path('my-applications/', views.my_applications, name='my_applications'),
    path('logout/', views.logout_candidate, name='logout'),
]
