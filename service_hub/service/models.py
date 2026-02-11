from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.


class CustomUser(AbstractUser):
    USER_TYPES=[
        ('user','User'),
        ('provider','Provider'),
        ('admin','Admin')
    ]
    full_name=models.CharField(max_length=100, null=True)
    user_types=models.CharField(max_length=100, null=True, choices=USER_TYPES)

    def __str__(self):
        return self.username
    
class Category(models.Model):
    name=models.CharField(max_length=100, null=True)
    description=models.TextField(null=True)

    def __str__(self):
        return self.name
    
class Service(models.Model):
    STATUS=[
        ('pending','Pending'),
        ('inprogress','Inprogress'),
        ('complete','Complete'),
    ]
    title=models.CharField(max_length=100, null=True)
    description=models.CharField(max_length=100, null=True)
    image=models.ImageField(max_length=100, null=True, upload_to="Pics")
    status=models.CharField(null=True, choices=STATUS)
    user=models.ForeignKey(CustomUser, on_delete=models.CASCADE, null=True )
    category=models.ForeignKey(Category, on_delete=models.CASCADE, null=True)

    def __str__(self):
        return self.title
    
class Application(models.Model):
    provider=models.ForeignKey(CustomUser, on_delete=models.CASCADE, null=True, related_name="provider_name")
    post=models.ForeignKey(Service, on_delete=models.CASCADE, null=True, related_name="Post_name")
    message=models.TextField(null=True)
    resume=models.FileField(upload_to="resumes/", null=True)
    applied_date=models.DateField(auto_now=True, null=True)

    def __str__(self):
        return f"{self.provider.full_name}-{self.post.title}"

class Profile(models.Model):
    user=models.OneToOneField(CustomUser, on_delete=models.CASCADE, null=True)
    bio=models.TextField(null=True)
    profile_pic=models.ImageField(upload_to="profile_pics/", null=True)

    def __str__(self):
        return self.user.username