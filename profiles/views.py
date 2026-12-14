<<<<<<< HEAD
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .forms import ProfileForm
from .models import Profile
from posts.access import visible_posts_for
from friends.models import FriendRequest, Friendship, Follow
from django.db.models import Q

User = get_user_model()


def profile_detail(request, username):
    person = get_object_or_404(User, username=username)
    profile, _ = Profile.objects.get_or_create(user=person)
    posts = visible_posts_for(request.user).filter(author=person).order_by("-created_at")
    is_friend = False
    outgoing_request = incoming_request = None
    is_following = False
    if request.user.is_authenticated and request.user != person:
        is_friend = Friendship.objects.filter(
            Q(user1=request.user, user2=person) | Q(user1=person, user2=request.user)
        ).exists()
        outgoing_request = FriendRequest.objects.filter(
            sender=request.user, receiver=person, status=FriendRequest.Status.PENDING
        ).first()
        incoming_request = FriendRequest.objects.filter(
            sender=person, receiver=request.user, status=FriendRequest.Status.PENDING
        ).first()
        is_following = Follow.objects.filter(follower=request.user, following=person).exists()
    return render(request, "profiles/detail.html", {
        "profile_user": person, "profile": profile, "posts": posts,
        "is_friend": is_friend, "outgoing_request": outgoing_request,
        "incoming_request": incoming_request, "is_following": is_following,
    })


@login_required
def profile_edit(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    form = ProfileForm(request.POST or None, request.FILES or None, instance=profile)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("profiles:detail", username=request.user.username)
    return render(request, "profiles/edit.html", {"form": form})
=======
from django.shortcuts import render

# Create your views here.
>>>>>>> origin/main
