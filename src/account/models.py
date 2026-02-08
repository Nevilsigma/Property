from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    USER_TYPE_CHOICES=(
        ('standard','Standard'),
        ('admin','Admin')
    )
   
    user_type= models.CharField(max_length=10, choices=USER_TYPE_CHOICES, default='standard')
    image = models.ImageField(upload_to='profil_image', blank=True)
    job = models.CharField(max_length=100, blank=True)
    tel= models.CharField(blank=True, null=True, max_length=30)
    localisation=models.TextField(max_length=100,blank=True, null=True)
    full_name=models.CharField(max_length=225, blank=True, null=True)
    is_active = models.BooleanField(default=True)
    nationality = models.CharField(max_length=50, blank=True, null=True)
    first_name=None
    last_name=None

  
