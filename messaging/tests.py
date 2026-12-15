from django.contrib.auth import get_user_model
from django.test import TestCase
from .models import Conversation, ConversationMember

User = get_user_model()


class DirectConversationTests(TestCase):
    def setUp(self):
        self.alice = User.objects.create_user(
            username="alice", email="alice@example.com", password="Strong-Test-Password-928!"
        )
        self.bob = User.objects.create_user(
            username="bob", email="bob@example.com", password="Strong-Test-Password-928!"
        )

    def test_start_conversation_creates_two_members(self):
        self.client.force_login(self.alice)
        response = self.client.post(f"/messages/start/{self.bob.pk}/")
        self.assertEqual(response.status_code, 302)
        conversation = Conversation.objects.get()
        self.assertEqual(conversation.memberships.count(), 2)
        self.assertEqual(set(conversation.memberships.values_list("user_id", flat=True)), {self.alice.pk, self.bob.pk})

    def test_start_conversation_reuses_existing_direct_chat(self):
        conversation = Conversation.objects.create(is_group=False)
        ConversationMember.objects.create(conversation=conversation, user=self.alice)
        ConversationMember.objects.create(conversation=conversation, user=self.bob)
        self.client.force_login(self.alice)
        response = self.client.post(f"/messages/start/{self.bob.pk}/")
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Conversation.objects.count(), 1)
