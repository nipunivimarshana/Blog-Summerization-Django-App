# posts/urls.py
from django.urls import path
from . import views

urlpatterns = [
    # When a user visits the main page (''), run the post_list view.
    # The name='post_list' is a nickname we can use in our templates.
    path('', views.post_list, name='post_list'),

    # When a user visits a path like '/post/1/', run the post_detail view.
    # <int:pk> captures the number (1) and passes it to the view as the 'pk' argument.
    path('post/<int:pk>/', views.post_detail, name='post_detail'),

    # This is our existing API url
    path('api/posts/', views.PostListAPIView.as_view(), name='post-list-api'),
]