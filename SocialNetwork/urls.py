
from django.contrib import admin
from django.urls import include, path
from django.conf import settings
from django.conf.urls.static import static
from posts.views import feed
from .search_views import search

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", feed, name="feed"),
    path("accounts/", include("accounts.urls")),
    path("profile/", include("profiles.urls")),
    path("posts/", include("posts.urls")),
    path("friends/", include("friends.urls")),
    path("communities/", include("communities.urls")),
    path("messages/", include("messaging.urls")),
    path("notifications/", include("notifications.urls")),
    path("reviews/", include("reviews.urls")),
    path("events/", include("events.urls")),
    path("search/", search, name="search"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

