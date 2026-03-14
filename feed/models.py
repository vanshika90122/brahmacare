from django.db import models

# Create your models here.
 
# feed/models.py

from django.db import models

class FeedPost(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    image = models.ImageField(upload_to='feed_images/', blank=True, null=True)  # New field for image

    def __str__(self):
        return self.title
 

 