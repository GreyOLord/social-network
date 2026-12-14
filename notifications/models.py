<<<<<<< HEAD
from django.conf import settings
from django.db import models


class Notification(models.Model):
    class Type(models.TextChoices):
        FRIEND_REQUEST = "friend_request", "Запит у друзі"
        FRIEND_ACCEPTED = "friend_accepted", "Запит прийнято"
        COMMENT = "comment", "Коментар"
        LIKE = "like", "Вподобання"
        MESSAGE = "message", "Повідомлення"
        COMMUNITY = "community", "Спільнота"

    recipient = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="notifications")
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="actions_notifications", null=True, blank=True)
    notification_type = models.CharField(max_length=30, choices=Type.choices)
    message = models.TextField(blank=True)
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    target_post = models.ForeignKey("posts.Post", on_delete=models.CASCADE, null=True, blank=True, related_name="notifications")

    class Meta:
        ordering = ["-created_at"]
=======
from django.db import models

# Create your models here.
>>>>>>> origin/main
