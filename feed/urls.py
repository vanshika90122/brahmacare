 
# feed/urls.py

from django.urls import path
from .views import feed_view, create_post

urlpatterns = [
    path('', feed_view, name='feed'),  # Display the feed
    path('create/', create_post, name='create_post'),  # Create post view
]