from django.contrib.auth.models import User
from django.db import models

# Create your models here.
class Profile(models.Model):
    id = models.AutoField(primary_key=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE,related_name="profile")
    avatar = models.ImageField(upload_to='avatars/', blank=True)
    cover = models.ImageField(upload_to='covers/', blank=True)
    bio = models.TextField(blank=True)
    birth_date = models.DateField(null=True, blank=True)
    location = models.TextField(blank=True)