# posts/views.py
from django.shortcuts import render, get_object_or_404
from .models import Post
from rest_framework import generics
from .serializers import PostSerializer

# ---- NEW VIEW 1: For the list of all posts ----
def post_list(request):
    # 1. Fetch all Post objects from the database, ordering by the newest first.
    posts = Post.objects.all().order_by('-created_at')
    # 2. Render the 'post_list.html' template, passing the 'posts' data to it.
    return render(request, 'posts/post_list.html', {'posts': posts})


# ---- NEW VIEW 2: For a single, detailed post ----
def post_detail(request, pk):
    # 1. Fetch one Post object using its primary key (pk), or show a 404 error if not found.
    post = get_object_or_404(Post, pk=pk)
    # 2. Render the 'post_detail.html' template, passing the single 'post' object to it.
    return render(request, 'posts/post_detail.html', {'post': post})


# ---- This is our existing API view ----
class PostListAPIView(generics.ListAPIView):
    queryset = Post.objects.all().order_by('-created_at')
    serializer_class = PostSerializer