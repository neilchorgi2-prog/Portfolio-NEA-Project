from django.db import models
from django.contrib.auth.models import AbstractBaseUser
# Create your models here.

#I am creating a custom user model by following the database design I specidied

#This is inhertining the AbstractBaseUser Class
class CustomUser(AbstractBaseUser):
    username = None
    name = models.CharField(max_length=255)
    email = models.EmailField(max_length=255, unique= True)
    dateofbirth = models.DateField()

    USERNAME_FIELD = ['email']
    REQUIRED_FIELDS = ['name','email','dateofbirth']