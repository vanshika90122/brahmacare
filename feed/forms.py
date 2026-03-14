 
# feed/forms.py

from django import forms
from .models import FeedPost

class FeedPostForm(forms.ModelForm):
    class Meta:
        model = FeedPost
        fields = ['title', 'content', 'image']  # Include the image field