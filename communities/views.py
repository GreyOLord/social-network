<<<<<<< HEAD
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import CommunityForm
from .models import Community, Membership
from notifications.models import Notification


def community_list(request):
    communities = Community.objects.all().order_by("name")
    if not request.user.is_authenticated:
        communities = communities.filter(is_private=False)
    return render(request, "communities/list.html", {"communities": communities})


@login_required
def community_create(request):
    form = CommunityForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        community = form.save(commit=False)
        community.creator = request.user
        community.save()
        Membership.objects.create(user=request.user, community=community, role=Membership.Role.OWNER)
        return redirect("communities:detail", slug=community.slug)
    return render(request, "communities/create.html", {"form": form})


def community_detail(request, slug):
    community = get_object_or_404(Community, slug=slug)
    membership = None
    if request.user.is_authenticated:
        membership = community.memberships.filter(user=request.user).first()
    is_member = bool(membership and not membership.is_banned)
    if community.is_private and not is_member:
        from django.http import HttpResponseForbidden
        return HttpResponseForbidden("Ця спільнота приватна.")
    return render(request, "communities/detail.html", {
        "community": community, "is_member": is_member, "membership": membership,
    })


@login_required
@require_POST
def toggle_membership(request, slug):
    community = get_object_or_404(Community, slug=slug)
    membership = Membership.objects.filter(user=request.user, community=community).first()
    if membership and membership.is_banned:
        from django.http import HttpResponseForbidden
        return HttpResponseForbidden("Вас заблоковано в цій спільноті.")
    if membership:
        if membership.role != Membership.Role.OWNER:
            membership.delete()
    elif not community.is_private:
        Membership.objects.create(user=request.user, community=community)
        if community.creator_id != request.user.pk:
            Notification.objects.create(
                recipient=community.creator, actor=request.user,
                notification_type=Notification.Type.COMMUNITY,
                message=f"{request.user.username} приєднався(лася) до спільноти «{community.name}».",
            )
    return redirect("communities:detail", slug=slug)
=======
from django.shortcuts import render

# Create your views here.
>>>>>>> origin/main
