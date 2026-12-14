<<<<<<< HEAD
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.db import transaction
from django.contrib.auth import get_user_model
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from django.utils import timezone
from .models import Conversation, ConversationMember, Message
from notifications.models import Notification

User = get_user_model()


@login_required
def conversation_list(request):
    conversations = Conversation.objects.filter(memberships__user=request.user).distinct().order_by("-updated_at")
    for conversation in conversations:
        other = conversation.memberships.exclude(user=request.user).select_related("user").first()
        conversation.display_name = conversation.name or (other.user.username if other else "Особиста розмова")
    return render(request, "messaging/list.html", {"conversations": conversations})


@login_required
def conversation_detail(request, pk):
    conversation = get_object_or_404(Conversation, pk=pk, memberships__user=request.user)
    messages = conversation.messages.select_related("sender").all()
    other_members = conversation.memberships.exclude(user=request.user).select_related("user")
    other_names = [member.user.username for member in other_members]
    conversation_title = conversation.name or (", ".join(other_names) if other_names else "Особиста розмова")
    return render(request, "messaging/detail.html", {
        "conversation": conversation, "chat_messages": messages,
        "conversation_title": conversation_title,
    })


@login_required
@require_POST
def start_conversation(request, user_id):
    target = get_object_or_404(User, pk=user_id)
    if target == request.user:
        return redirect("messaging:list")

    current_user_conversations = ConversationMember.objects.filter(
        user=request.user
    ).values("conversation_id")
    target_conversations = ConversationMember.objects.filter(
        user=target
    ).values("conversation_id")
    existing = Conversation.objects.filter(
        is_group=False, pk__in=current_user_conversations
    ).filter(pk__in=target_conversations).annotate(
        member_count=Count("memberships", distinct=True)
    ).filter(member_count=2).first()
    if existing:
        return redirect("messaging:detail", pk=existing.pk)

    with transaction.atomic():
        conversation = Conversation.objects.create(is_group=False)
        ConversationMember.objects.bulk_create([
            ConversationMember(conversation=conversation, user=request.user),
            ConversationMember(conversation=conversation, user=target),
        ])
    return redirect("messaging:detail", pk=conversation.pk)


@login_required
@require_POST
def send_message(request, pk):
    conversation = get_object_or_404(Conversation, pk=pk, memberships__user=request.user)
    content = request.POST.get("content", "").strip()
    if content:
        Message.objects.create(conversation=conversation, sender=request.user, content=content)
        Conversation.objects.filter(pk=pk).update(updated_at=timezone.now())
        recipients = conversation.memberships.exclude(user=request.user).select_related("user")
        Notification.objects.bulk_create([
            Notification(
                recipient=member.user, actor=request.user,
                notification_type=Notification.Type.MESSAGE,
                message=f"{request.user.username} надіслав(ла) тобі повідомлення.",
            )
            for member in recipients
        ])
    return redirect("messaging:detail", pk=pk)
=======
from django.shortcuts import render

# Create your views here.
>>>>>>> origin/main
