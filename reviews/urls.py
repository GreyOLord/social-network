from django.urls import path
from . import views

app_name = "reviews"
urlpatterns = [
    path("community/<slug:slug>/", views.community_reviews, name="community"),
    path("community/<slug:slug>/submit/", views.create_or_update_review, name="submit"),
]
