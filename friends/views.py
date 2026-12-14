<<<<<<< HEAD
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from django.shortcuts import get_object_or_404, redirect, render
from django.db.models import Q
from django.views.decorators.http import require_POST
from .models import FriendRequest, Friendship, Follow
from notifications.models import Notification
from SocialNetwork.utils import safe_redirect_back

User = get_user_model()


@login_required
def friends_list(request):
    incoming_requests = FriendRequest.objects.filter(
        receiver=request.user, status=FriendRequest.Status.PENDING
    ).select_related("sender").order_by("-created_at")
    outgoing_requests = FriendRequest.objects.filter(
        sender=request.user, status=FriendRequest.Status.PENDING
    ).select_related("receiver").order_by("-created_at")
    friendships = Friendship.objects.filter(Q(user1=request.user) | Q(user2=request.user)).select_related("user1", "user2")
    friend_users = [relation.user2 if relation.user1_id == request.user.pk else relation.user1 for relation in friendships]
    return render(request, "friends/list.html", {
        "incoming_requests": incoming_requests,
        "outgoing_requests": outgoing_requests,
        "friend_users": friend_users,
    })


@login_required
@require_POST
def send_request(request, user_id):
    target = get_object_or_404(User, pk=user_id)
    if target != request.user:
        already_friends = Friendship.objects.filter(
            Q(user1=request.user, user2=target) | Q(user1=target, user2=request.user)
        ).exists()
        reverse_pending = FriendRequest.objects.filter(sender=target, receiver=request.user, status=FriendRequest.Status.PENDING).exists()
        if not already_friends and not reverse_pending:
            friend_request, created = FriendRequest.objects.get_or_create(
                sender=request.user, receiver=target, status=FriendRequest.Status.PENDING
            )
            if created:
                Notification.objects.create(
                    recipient=target, actor=request.user,
                    notification_type=Notification.Type.FRIEND_REQUEST,
                    message=f"{request.user.username} надіслав(ла) тобі запит у друзі.",
                )
    return safe_redirect_back(request, "feed")


@login_required
@require_POST
def respond_request(request, request_id, action):
    friend_request = get_object_or_404(FriendRequest, pk=request_id, receiver=request.user, status=FriendRequest.Status.PENDING)
    if action == "accept":
        friend_request.status = FriendRequest.Status.ACCEPTED
        friend_request.save(update_fields=["status", "updated_at"])
        FriendRequest.objects.filter(
            sender=request.user, receiver=friend_request.sender,
            status=FriendRequest.Status.PENDING,
        ).update(status=FriendRequest.Status.CANCELED)
        first, second = sorted([friend_request.sender_id, friend_request.receiver_id])
        Friendship.objects.get_or_create(user1_id=first, user2_id=second)
        Notification.objects.create(
            recipient=friend_request.sender, actor=request.user,
            notification_type=Notification.Type.FRIEND_ACCEPTED,
            message=f"{request.user.username} прийняв(ла) твій запит у друзі.",
        )
    elif action == "reject":
        friend_request.status = FriendRequest.Status.REJECTED
        friend_request.save(update_fields=["status", "updated_at"])
    return safe_redirect_back(request, "feed")


@login_required
@require_POST
def toggle_follow(request, user_id):
    target = get_object_or_404(User, pk=user_id)
    if target != request.user:
        relation, created = Follow.objects.get_or_create(follower=request.user, following=target)
        if not created:
            relation.delete()
    return safe_redirect_back(request, "feed")
=======
from django.shortcuts import render

# Create your views here.
>>>>>>> origin/main
