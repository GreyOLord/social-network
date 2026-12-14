from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.db.models import Q
from django.http import HttpResponseForbidden
from communities.models import Community
from django.views.decorators.http import require_POST
from .forms import EventForm
from .models import Event, EventParticipant
from notifications.models import Notification


def event_list(request):
    events = Event.objects.select_related("creator", "community")
    if request.user.is_authenticated:
        events = events.filter(Q(community__isnull=True) | Q(community__is_private=False) | Q(community__memberships__user=request.user, community__memberships__is_banned=False)).distinct()
    else:
        events = events.filter(Q(community__isnull=True) | Q(community__is_private=False))
    joined_event_ids = []
    if request.user.is_authenticated:
        joined_event_ids = list(EventParticipant.objects.filter(user=request.user, event__in=events).values_list("event_id", flat=True))
    return render(request, "events/list.html", {"events": events, "joined_event_ids": joined_event_ids})


@login_required
def event_create(request):
    form = EventForm(request.POST or None)
    if request.user.is_authenticated:
        form.fields["community"].queryset = Community.objects.filter(Q(is_private=False) | Q(memberships__user=request.user, memberships__is_banned=False)).distinct()
    if request.method == "POST" and form.is_valid():
        event = form.save(commit=False)
        event.creator = request.user
        event.save()
        return redirect("events:list")
    return render(request, "events/create.html", {"form": form})


@login_required
@require_POST
def toggle_participation(request, pk):
    event = get_object_or_404(Event, pk=pk)
    if event.community_id and event.community.is_private and not event.community.memberships.filter(user=request.user, is_banned=False).exists():
        return HttpResponseForbidden("Ця подія доступна лише учасникам приватної спільноти.")
    participant, created = EventParticipant.objects.get_or_create(event=event, user=request.user)
    if not created:
        participant.delete()
    elif event.creator_id != request.user.pk:
        Notification.objects.create(
            recipient=event.creator, actor=request.user,
            notification_type=Notification.Type.COMMUNITY,
            message=f"{request.user.username} долучився(лася) до події «{event.title}».",
        )
    return redirect("events:list")
