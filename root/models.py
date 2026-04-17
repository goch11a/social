from django.db import models
from django.contrib.auth.models import User

class Post(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} by {self.id}"

class Comments(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

class Friendrequest(models.Model):
    from_user = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='sent_request')
    to_user = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='receive_request')
    aaccepted = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)