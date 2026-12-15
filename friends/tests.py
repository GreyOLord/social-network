from django.contrib.auth import get_user_model
from django.test import TestCase
from notifications.models import Notification
from .models import FriendRequest, Friendship

User = get_user_model()


class FriendWorkflowTests(TestCase):
    def setUp(self):
        self.alice = User.objects.create_user(
            username="alice", email="alice@example.com", password="Strong-Test-Password-928!"
        )
        self.bob = User.objects.create_user(
            username="bob", email="bob@example.com", password="Strong-Test-Password-928!"
        )

    def test_friend_request_and_acceptance(self):
        self.client.force_login(self.alice)
        response = self.client.post(f"/friends/request/{self.bob.pk}/")
        self.assertEqual(response.status_code, 302)
        friend_request = FriendRequest.objects.get(sender=self.alice, receiver=self.bob)
        self.assertTrue(Notification.objects.filter(recipient=self.bob, actor=self.alice).exists())

        self.client.force_login(self.bob)
        response = self.client.post(f"/friends/request/{friend_request.pk}/accept/")
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Friendship.objects.filter(user1=self.alice, user2=self.bob).exists())

    def test_friends_page_requires_login(self):
        response = self.client.get("/friends/")
        self.assertEqual(response.status_code, 302)
