# posts/serializers.py
from rest_framework import serializers
from .models import Post

class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        # Choose the fields you want in your API
        fields = ['id', 'title', 'summary', 'created_at']