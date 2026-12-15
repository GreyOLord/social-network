from django.contrib.auth import get_user_model
from django.test import TestCase
from friends.models import Friendship
from .access import user_can_view_post
from .models import Post

User = get_user_model()


class PostVisibilityTests(TestCase):
    def setUp(self):
        self.author = User.objects.create_user(username="author", email="author@example.com", password="Strong-Test-Password-928!")
        self.other = User.objects.create_user(username="other", email="other@example.com", password="Strong-Test-Password-928!")
        self.public_post = Post.objects.create(author=self.author, content="Public", visibility=Post.Visibility.PUBLIC)
        self.friends_post = Post.objects.create(author=self.author, content="Friends", visibility=Post.Visibility.FRIENDS)
        self.private_post = Post.objects.create(author=self.author, content="Private", visibility=Post.Visibility.PRIVATE)

    def test_public_post_is_visible_to_anonymous_user(self):
        from django.contrib.auth.models import AnonymousUser
        self.assertTrue(user_can_view_post(AnonymousUser(), self.public_post))

    def test_private_post_is_only_visible_to_author(self):
        self.assertTrue(user_can_view_post(self.author, self.private_post))
        self.assertFalse(user_can_view_post(self.other, self.private_post))

    def test_friends_post_is_visible_after_friendship(self):
        self.assertFalse(user_can_view_post(self.other, self.friends_post))
        first, second = sorted([self.author.pk, self.other.pk])
        Friendship.objects.create(user1_id=first, user2_id=second)
        self.assertTrue(user_can_view_post(self.other, self.friends_post))
