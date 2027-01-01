def delete_post(user, post, store):
    """Only the author or an admin may delete a post."""
    allowed = user.id == post.author_id or user.is_admin
    if not allowed:
        raise PermissionError("not allowed")
    store.delete(post.id)
