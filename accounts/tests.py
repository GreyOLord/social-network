from django.test import TestCase
from .forms import RegisterForm
from .models import User


class RegistrationTests(TestCase):
    def test_registration_form_accepts_valid_user(self):
        form = RegisterForm(data={
            "username": "testuser",
            "email": "test@example.com",
            "password1": "Strong-Test-Password-928!",
            "password2": "Strong-Test-Password-928!",
        })
        self.assertTrue(form.is_valid(), form.errors)

    def test_email_must_be_unique(self):
        User.objects.create_user(username="first", email="same@example.com", password="Strong-Test-Password-928!")
        form = RegisterForm(data={
            "username": "second",
            "email": "SAME@example.com",
            "password1": "Strong-Test-Password-928!",
            "password2": "Strong-Test-Password-928!",
        })
        self.assertFalse(form.is_valid())
        self.assertIn("email", form.errors)


class AuthenticationGateTests(TestCase):
    def test_guest_is_redirected_from_feed_to_login(self):
        response = self.client.get("/")
        self.assertRedirects(response, "/accounts/login/?next=/", fetch_redirect_response=False)

    def test_guest_can_open_login_and_registration(self):
        self.assertEqual(self.client.get("/accounts/login/").status_code, 200)
        self.assertEqual(self.client.get("/accounts/register/").status_code, 200)

    def test_authenticated_user_can_open_feed(self):
        User.objects.create_user(username="member", email="member@example.com", password="Strong-Test-Password-928!")
        self.client.login(username="member", password="Strong-Test-Password-928!")
        self.assertEqual(self.client.get("/").status_code, 200)
