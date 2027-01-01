def average_score(reviews):
    """Average score of a product's reviews, which may have none yet."""
    if not reviews:
        return None
    total = 0
    for review in reviews:
        total += review["score"]
    return total / len(reviews)
