from django.db.models import Q
from .models import Post


def visible_posts_for(user):
    """Return posts the given user is allowed to see (anonymous users see public posts)."""
    queryset = Post.objects.select_related("author", "community")
    if not getattr(user, "is_authenticated", False):
        return queryset.filter(visibility=Post.Visibility.PUBLIC, community__isnull=True)

    from friends.models import Friendship
    from communities.models import Membership

    # Build the set of friends as a database subquery (without loading all users).
    from django.db.models import Subquery
    first_ids = Friendship.objects.filter(user2=user).values("user1_id")
    second_ids = Friendship.objects.filter(user1=user).values("user2_id")
    allowed_friend_ids = first_ids.union(second_ids)
    member_community_ids = Membership.objects.filter(user=user, is_banned=False).values("community_id")

    personal_posts = queryset.filter(
        Q(community__isnull=True) & (
            Q(author=user)
            | Q(visibility=Post.Visibility.PUBLIC)
            | Q(visibility=Post.Visibility.FRIENDS, author_id__in=Subquery(allowed_friend_ids))
        )
    )
    community_posts = queryset.filter(community_id__in=Subquery(member_community_ids))
    return (personal_posts | community_posts).distinct()


def user_can_view_post(user, post):
    return visible_posts_for(user).filter(pk=post.pk).exists()
