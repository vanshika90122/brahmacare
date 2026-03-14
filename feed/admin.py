from django.contrib import admin

# Register your models here.
# feed/admin.py

from django.contrib import admin
from .models import FeedPost

admin.site.register(FeedPost)
