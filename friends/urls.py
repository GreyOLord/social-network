from django.urls import path
from . import views

app_name = "friends"
urlpatterns = [
    path("", views.friends_list, name="list"),
    path("request/<int:user_id>/", views.send_request, name="send_request"),
    path("request/<int:request_id>/<str:action>/", views.respond_request, name="respond_request"),
    path("follow/<int:user_id>/", views.toggle_follow, name="toggle_follow"),
]
