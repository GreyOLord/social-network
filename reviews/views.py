from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from communities.models import Community, Membership
from .forms import ReviewForm
from .models import Review


def community_reviews(request, slug):
    community = get_object_or_404(Community, slug=slug)
    if community.is_private and not (request.user.is_authenticated and community.memberships.filter(user=request.user, is_banned=False).exists()):
        from django.http import HttpResponseForbidden
        return HttpResponseForbidden("Ця спільнота приватна.")
    reviews = community.reviews.select_related("author")
    own_review = None
    can_review = False
    if request.user.is_authenticated:
        can_review = Membership.objects.filter(user=request.user, community=community, is_banned=False).exists()
        if can_review:
            own_review = Review.objects.filter(author=request.user, community=community).first()
    form = ReviewForm(instance=own_review)
    return render(request, "reviews/community_reviews.html", {
        "community": community, "reviews": reviews, "form": form,
        "can_review": can_review, "own_review": own_review,
    })


@login_required
@require_POST
def create_or_update_review(request, slug):
    community = get_object_or_404(Community, slug=slug)
    if not Membership.objects.filter(user=request.user, community=community, is_banned=False).exists():
        from django.http import HttpResponseForbidden
        return HttpResponseForbidden("Оцінювати спільноту можуть лише її учасники.")
    review = Review.objects.filter(author=request.user, community=community).first()
    form = ReviewForm(request.POST, instance=review)
    if form.is_valid():
        saved_review = form.save(commit=False)
        saved_review.author = request.user
        saved_review.community = community
        saved_review.save()
    return redirect("reviews:community", slug=slug)
