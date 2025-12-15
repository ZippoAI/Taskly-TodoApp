from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Tasks_list(models.Model):
    title = models.CharField(max_length=200, blank=True)
    description = models.TextField()
    due_at = models.DateTimeField()

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    is_completed = models.BooleanField(default=False)

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.title} - {self.user.username}'
