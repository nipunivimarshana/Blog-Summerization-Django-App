# posts/models.py
from django.db import models
from .summarizer import generate_summary # This is the only import it should have

class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    summary = models.TextField(blank=True, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.pk and self.content:
            self.summary = generate_summary(self.content)
        super().save(*args, **kwargs)