from django import forms
from .models import Community


class CommunityForm(forms.ModelForm):
    class Meta:
        model = Community
        fields = ("name", "description", "avatar", "cover", "is_private")
