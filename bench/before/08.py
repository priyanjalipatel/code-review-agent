def delete_post(user, post, store):
    """Only the author or an admin may delete a post."""
    if user.id != post.author_id and not user.is_admin:
        raise PermissionError("not allowed")
    store.delete(post.id)
