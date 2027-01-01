import os

UPLOADS = os.path.realpath("/srv/app/uploads")


def read_upload(filename):
    """Return an uploaded file. The name comes from the web request."""
    path = os.path.realpath(os.path.join(UPLOADS, filename))
    if os.path.commonpath([UPLOADS, path]) != UPLOADS:
        raise ValueError("bad file name")
    with open(path, "rb") as f:
        return f.read()
