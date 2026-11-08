from django.db import models

# Create your models here.
class Conversation(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=200)
    is_group = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    cover = models.ImageField(upload_to='covers/', blank=True)

class ConversationMember (models.Model):
    conversation = models.ForeignKey('Conversation', on_delete=models.CASCADE)
    user = models.ForeignKey('User', on_delete=models.CASCADE)
    joined_at = models.DateTimeField(auto_now_add=True)

class Message (models.Model):
    id = models.AutoField(primary_key=True)
    conversation = models.ForeignKey('Conversation', on_delete=models.CASCADE)
    sender = models.ForeignKey('User', on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)