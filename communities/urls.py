from django.urls import path
from . import views

app_name = "communities"
urlpatterns = [
    path("", views.community_list, name="list"),
    path("create/", views.community_create, name="create"),
    path("<slug:slug>/", views.community_detail, name="detail"),
    path("<slug:slug>/membership/", views.toggle_membership, name="toggle_membership"),
]
