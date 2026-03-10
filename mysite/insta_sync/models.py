from django.db import models


class Post(models.Model):
    instagram_id = models.CharField(max_length=64, unique=True)
    caption = models.TextField(blank=True, default='')
    media_url = models.URLField(blank=True, default='')
    timestamp = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.instagram_id}'

    def get_comments_count(self):
        return self.comments.count()


class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    instagram_id = models.CharField(max_length=64, unique=True)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.post}, {self.text[:30]}'