from django.db import models

# Create your models here.
class Community(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=200)
    description = models.TextField()
    avatar = models.ImageField(upload_to='avatars')
    cover = models.ImageField(upload_to='covers/', blank=True)
    creator = models.ForeignKey('User', on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)


class Membership(models.Model):
    user = models.ForeignKey('User', on_delete=models.CASCADE)
    community = models.ForeignKey('Community', on_delete=models.CASCADE)
    role = models.CharField(max_length=200)
    joined_at = models.DateTimeField(auto_now_add=True)
    banned = models.BooleanField(default=False)
    reason_of_banned = models.TextField(blank=True)