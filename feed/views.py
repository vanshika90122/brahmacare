from django.shortcuts import render

# Create your views here.
 # feed/views.py

from django.shortcuts import render, redirect
from .models import FeedPost
from .forms import FeedPostForm

def feed_view(request):
    posts = FeedPost.objects.all().order_by('-created_at')  # Fetch all posts
    return render(request, 'feed/feed.html', {'posts': posts})

 
def create_post(request):
    if request.method == "POST":
        form = FeedPostForm(request.POST, request.FILES)  # Include request.FILES
        if form.is_valid():
            form.save()  # Save the post with the image
            return redirect('feed')
    else:
        form = FeedPostForm()
    return render(request, 'feed/create_post.html', {'form': form})
