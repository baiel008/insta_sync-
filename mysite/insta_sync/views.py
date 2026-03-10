from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Post
from .pagination import PostCursorPagination
from .serializers import CommentCreateSerializer, CommentSerializer, PostListSerializer
from .services import post_comment, sync_posts


class SyncPostsAPIView(APIView):
    def post(self, request):
        sync_posts()
        return Response({"detail": "synced"}, status=status.HTTP_200_OK)


class PostListAPIView(generics.ListAPIView):
    queryset = Post.objects.all().order_by("-timestamp")
    serializer_class = PostListSerializer
    pagination_class = PostCursorPagination


class PostCommentAPIView(APIView):
    def post(self, request, pk):
        post = Post.objects.filter(pk=pk).first()
        if not post:
            return Response({"detail": "not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = CommentCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        try:
            comment = post_comment(post=post, text=serializer.validated_data["text"])
        except Exception:
            return Response(
                {"detail": "post does not exist in instagram"},
                status=status.HTTP_404_NOT_FOUND,
            )

        return Response(CommentSerializer(comment).data, status=status.HTTP_201_CREATED)