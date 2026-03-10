from .models import Post, Comment
from .instagram_client import InstagramClient


def sync_posts() -> None:
    client = InstagramClient()
    posts = client.get_posts()

    for item in posts:
        Post.objects.update_or_create(
            instagram_id=item["id"],
            defaults={
                "caption": item.get("caption", ""),
                "media_url": item.get("media_url", ""),
                "timestamp": item["timestamp"],
            },
        )


def post_comment(post: Post, text: str) -> Comment:
    client = InstagramClient()
    result = client.post_comment(post_instagram_id=post.instagram_id, text=text)

    comment = Comment.objects.create(
        post=post,
        instagram_id=result["id"],
        text=text,
    )
    return comment