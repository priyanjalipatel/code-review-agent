def add_tag(tag, tags=None):
    """Add a tag to a list, starting a new list if none is given."""
    if tags is None:
        tags = []
    tags.append(tag)
    return tags
