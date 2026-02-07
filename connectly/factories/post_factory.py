from django.contrib.auth import get_user_model
from ..models import Post

User = get_user_model()

class PostFactory:
    @staticmethod
    def create_post(post_type, title, content='', metadata=None, author=None):
        if author is None:
            raise ValueError("Author is required")

        if post_type not in dict(Post.POST_TYPES):
            raise ValueError("Invalid post type")

        metadata = metadata or {}

        # type-specific validation
        if post_type == 'image' and 'file_size' not in metadata:
            raise ValueError("Image posts require file_size")
        if post_type == 'video' and 'duration' not in metadata:
            raise ValueError("Video posts require duration")

        return Post.objects.create(
            title=title,
            content=content,
            post_type=post_type,
            metadata=metadata,
            author=author
        )
