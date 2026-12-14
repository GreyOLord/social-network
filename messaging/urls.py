from django.urls import path
from . import views

app_name = "messaging"
urlpatterns = [
    path("start/<int:user_id>/", views.start_conversation, name="start"),
    path("", views.conversation_list, name="list"),
    path("<int:pk>/", views.conversation_detail, name="detail"),
    path("<int:pk>/send/", views.send_message, name="send_message"),
]
