
from django.db import models
from django.contrib.auth.models import User


class Recruiter(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    company_name = models.CharField(max_length=200)

    company_website = models.URLField(blank=True)

    company_location = models.CharField(max_length=150)

    phone = models.CharField(max_length=15)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.company_name}"
