def latest_reading(readings):
    """Return the newest reading, or None. The newest is at the end."""
    if not readings:
        return None
    return readings[len(readings) - 1]
