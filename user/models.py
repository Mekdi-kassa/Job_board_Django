from django.db import models


# Create your models here.
class UserRegistration(models.Model):
    first_name = models.CharField(max_length = 20)
    last_name = models.CharField(max_length = 20)
    email = models.EmailField(unique = True)
    username = models.CharField(max_length = 30 , unique = True)
    password = models.CharField(max_lenght = 128)
    Resume = models.FileField(upload_to='resumes/', blank=True, null=True)
    About_you = models.TextField(blank = True)
    picture = models.ImageField(upload_to='profile_pics/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} {self.email}"

class CompanyRegistration(models.Model):
    company_name = models.CharField(max_length = 20)
    company_email = models.EmailField(unique = True)
    company_logo = models.ImageField(upload_to='company_logos/', blank=True, null=True)
    password = models.CharField(max_lenght = 128)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return f"{self.company_name} {self.company_name}"
    

    