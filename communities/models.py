<<<<<<< HEAD
from django.conf import settings
from django.db import models
from django.utils.text import slugify


class Community(models.Model):
    name = models.CharField(max_length=200, unique=True)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    description = models.TextField(blank=True)
    avatar = models.ImageField(upload_to="communities/avatars/", blank=True)
    cover = models.ImageField(upload_to="communities/covers/", blank=True)
    creator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="created_communities")
    is_private = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.name) or "community"
            candidate, counter = base, 1
            while Community.objects.filter(slug=candidate).exclude(pk=self.pk).exists():
                counter += 1
                candidate = f"{base}-{counter}"
            self.slug = candidate
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Membership(models.Model):
    class Role(models.TextChoices):
        OWNER = "owner", "Власник"
        ADMIN = "admin", "Адміністратор"
        MODERATOR = "moderator", "Модератор"
        MEMBER = "member", "Учасник"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="community_memberships")
    community = models.ForeignKey(Community, on_delete=models.CASCADE, related_name="memberships")
    role = models.CharField(max_length=10, choices=Role.choices, default=Role.MEMBER)
    joined_at = models.DateTimeField(auto_now_add=True)
    is_banned = models.BooleanField(default=False)
    ban_reason = models.TextField(blank=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["user", "community"], name="unique_community_member")]
=======
from django.db import models

# Create your models here.
>>>>>>> origin/main
