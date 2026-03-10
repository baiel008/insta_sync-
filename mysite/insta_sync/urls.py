from django.urls import path
from .views import *

urlpatterns = [
    path('sync/', SyncPostsAPIView.as_view(), name='sync_posts'),
    path('posts/', PostListAPIView.as_view(), name='post_list'),
    path('posts/<int:pk>/comment/', PostCommentAPIView.as_view(), name='post_comment'),
]