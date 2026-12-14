<<<<<<< HEAD
from django.contrib.auth.decorators import login_required
from notifications.models import Notification
from SocialNetwork.utils import safe_redirect_back
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import PostForm, CommentForm
from .models import Post, Like
from .access import visible_posts_for, user_can_view_post


def feed(request):
    posts = visible_posts_for(request.user).prefetch_related("likes", "comments")
    liked_post_ids = list(Like.objects.filter(user=request.user, post__in=posts).values_list("post_id", flat=True))
    return render(request, "posts/feed.html", {
        "posts": posts, "form": PostForm(), "liked_post_ids": liked_post_ids,
    })


@login_required
def post_create(request):
    form = PostForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        post = form.save(commit=False)
        post.author = request.user
        post.save()
        return redirect("feed")
    return render(request, "posts/create.html", {"form": form})


def post_detail(request, pk):
    post = get_object_or_404(Post.objects.select_related("author", "community"), pk=pk)
    if not user_can_view_post(request.user, post):
        return HttpResponseForbidden("У вас немає доступу до цієї публікації.")
    form = CommentForm(request.POST or None)
    if request.method == "POST" and request.user.is_authenticated and form.is_valid():
        comment = form.save(commit=False)
        comment.author, comment.post = request.user, post
        comment.save()
        if post.author_id != request.user.pk:
            Notification.objects.create(
                recipient=post.author, actor=request.user,
                notification_type=Notification.Type.COMMENT,
                message=f"{request.user.username} прокоментував(ла) твій допис.",
                target_post=post,
            )
        return redirect("posts:detail", pk=pk)
    return render(request, "posts/detail.html", {"post": post, "form": form})


@login_required
@require_POST
def post_like(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if not user_can_view_post(request.user, post):
        return HttpResponseForbidden("У вас немає доступу до цієї публікації.")
    like, created = Like.objects.get_or_create(user=request.user, post=post)
    if not created:
        like.delete()
    elif post.author_id != request.user.pk:
        Notification.objects.create(
            recipient=post.author, actor=request.user,
            notification_type=Notification.Type.LIKE,
            message=f"{request.user.username} вподобав(ла) твій допис.",
            target_post=post,
        )
    return safe_redirect_back(request, "feed")


@login_required
def post_edit(request, pk):
    post = get_object_or_404(Post, pk=pk, author=request.user)
    form = PostForm(request.POST or None, instance=post)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("posts:detail", pk=post.pk)
    return render(request, "posts/create.html", {"form": form, "editing": True})


@login_required
@require_POST
def post_delete(request, pk):
    post = get_object_or_404(Post, pk=pk, author=request.user)
    post.delete()
    return redirect("feed")
=======
from django.shortcuts import render

# Create your views here.
>>>>>>> origin/main
