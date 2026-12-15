from django.conf import settings
from django.shortcuts import redirect
from django.urls import reverse


class AuthenticationRequiredMiddleware:
    """Require login for every social-network page except account entry/recovery."""
    def __init__(self, get_response):
        self.get_response = get_response
        static_prefix = "/" + settings.STATIC_URL.lstrip("/")
        self.public_prefixes = (
            "/accounts/login/", "/accounts/register/", "/accounts/password-reset/",
            static_prefix, "/admin/",
        )

    def __call__(self, request):
        if not request.user.is_authenticated and not any(
            request.path_info.startswith(prefix) for prefix in self.public_prefixes
        ):
            return redirect(f"{reverse('accounts:login')}?next={request.get_full_path()}")
        return self.get_response(request)
