from django.db import models


class Video(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    
    CATEGORY_TECH = 'technology'
    CATEGORY_SPORTS = 'sports'
    CATEGORY_POLITICS = 'politics'
    CATEGORY_BUSINESS = 'business'
    CATEGORY_ENTERTAINMENT = 'entertainment'

    CATEGORY_CHOICES = [
        (CATEGORY_TECH, 'Tecnología'),
        (CATEGORY_SPORTS, 'Deportes'),
        (CATEGORY_POLITICS, 'Política'),
        (CATEGORY_BUSINESS, 'Negocios'),
        (CATEGORY_ENTERTAINMENT, 'Entretenimiento'),
    ]

    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default=CATEGORY_TECH)

    video_file = models.FileField(upload_to='videos/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Comment(models.Model):
    video = models.ForeignKey(Video, on_delete=models.CASCADE, related_name='comments')
    name = models.CharField(max_length=100)
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f"Comment by {self.name} on {self.video.title}"
