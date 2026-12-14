from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import render

from posts.models import Post
from posts.access import visible_posts_for
from communities.models import Community

User = get_user_model()


@login_required
def search(request):
    query = request.GET.get("q", "").strip()
    category = request.GET.get("type", "all")

    posts = Post.objects.none()
    users = User.objects.none()
    communities = Community.objects.none()

    if query:
        if category in ("all", "posts"):
            posts = visible_posts_for(request.user).filter(
                Q(content__icontains=query)
                | Q(author__username__icontains=query)
                | Q(community__name__icontains=query)
            ).distinct()

        if category in ("all", "people"):
            users = User.objects.filter(
                Q(username__icontains=query)
                | Q(first_name__icontains=query)
                | Q(last_name__icontains=query)
            ).exclude(pk=request.user.pk).distinct()

        if category in ("all", "communities"):
            communities = Community.objects.filter(
                Q(name__icontains=query)
                | Q(description__icontains=query)
            ).filter(
                Q(is_private=False)
                | Q(
                    memberships__user=request.user,
                    memberships__is_banned=False
                )
            ).distinct()

    return render(request, "search/results.html", {
        "query": query,
        "category": category,
        "posts": posts,
        "users": users,
        "communities": communities,
    })