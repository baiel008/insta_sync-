class InstagramClient:
    """Mock client that imitates Instagram API behaviour."""

    def get_posts(self) -> list[dict]:
        return [
            {
                "id": "insta_post_1",
                "caption": "First test post",
                "media_url": "https://example.com/post1.jpg",
                "timestamp": "2024-01-01T10:00:00Z",
            },
            {
                "id": "insta_post_2",
                "caption": "Second test post",
                "media_url": "https://example.com/post2.jpg",
                "timestamp": "2024-01-02T12:30:00Z",
            },
        ]

    def post_comment(self, post_instagram_id: str, text: str) -> dict:
        existing_post_ids = {"insta_post_1", "insta_post_2"}

        if post_instagram_id not in existing_post_ids:
            raise Exception("Post not found in Instagram")

        return {
            "id": f"comment_{post_instagram_id}_1",
            "text": text,
        }