import os

UPLOADS = "/srv/app/uploads"


def read_upload(filename):
    """Return an uploaded file. The name comes from the web request."""
    path = os.path.join(UPLOADS, filename)
    with open(path, "rb") as f:
        return f.read()
