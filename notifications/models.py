from django.db import models

# Create your models here.
class Notification(models.Model):
    id = models.AutoField(primary_key=True)
    recipient = models.ForeignKey('User', on_delete=models.CASCADE)
    actor = models.ForeignKey('User', on_delete=models.CASCADE)
    notification_type = models.CharField(max_length=200)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    target = models.ForeignKey('User', on_delete=models.CASCADE)
