from django.db import models
from django.contrib.auth.models import AbstractUser 
# Create your models here.

class User(AbstractUser):
    email=models.EmailField(unique=True)
    full_name=models.CharField(max_length=100,blank=True,null=True)
    profile_picture=models.ImageField(upload_to="profile/",blank=True,null=True)
    is_verfied=models.BooleanField(default=False)
    USERNAME_FIELD="email"
    REQUIRED_FIELDS = ['username']

def __str__(self):
    return self.email
