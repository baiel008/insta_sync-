from rest_framework import serializers

from .models import Comment, Post


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ["id", "instagram_id", "text", "created_at"]


class PostListSerializer(serializers.ModelSerializer):
    get_comments_count = serializers.SerializerMethodField()

    class Meta:
        model = Post
        fields = ["id", "instagram_id", "caption", "media_url", "timestamp", "get_comments_count"]

    def get_comments_count(self, obj):
        return obj.get_comments_count()


class PostDetailSerializer(serializers.ModelSerializer):
    comments = CommentSerializer(many=True, read_only=True)
    get_comments_count = serializers.SerializerMethodField()

    class Meta:
        model = Post
        fields = ["id", "instagram_id", "caption", "media_url", "timestamp", "get_comments_count", "comments"]

    def get_comments_count(self, obj):
        return obj.get_comments_count()


class CommentCreateSerializer(serializers.Serializer):
    text = serializers.CharField()