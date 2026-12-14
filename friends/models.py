<<<<<<< HEAD
from django.conf import settings
from django.db import models
from django.db.models import Q


class FriendRequest(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Очікує"
        ACCEPTED = "accepted", "Прийнято"
        REJECTED = "rejected", "Відхилено"
        CANCELED = "canceled", "Скасовано"

    sender = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="sent_friend_requests")
    receiver = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="received_friend_requests")
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.CheckConstraint(condition=~Q(sender=models.F("receiver")), name="friend_request_not_self"),
            models.UniqueConstraint(fields=["sender", "receiver"], condition=Q(status="pending"), name="unique_pending_friend_request"),
        ]


class Friendship(models.Model):
    user1 = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="friendships_as_user1")
    user2 = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="friendships_as_user2")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.CheckConstraint(condition=~Q(user1=models.F("user2")), name="friendship_not_self"),
            models.UniqueConstraint(fields=["user1", "user2"], name="unique_friendship_direction"),
        ]


class Follow(models.Model):
    follower = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="following_relations")
    following = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="follower_relations")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.CheckConstraint(condition=~Q(follower=models.F("following")), name="follow_not_self"),
            models.UniqueConstraint(fields=["follower", "following"], name="unique_follow_relation"),
        ]
=======
from django.db import models

# Create your models here.
>>>>>>> origin/main
