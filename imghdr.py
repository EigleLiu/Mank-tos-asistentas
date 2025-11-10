"""Small shim for the stdlib imghdr module.

This project runs in environments where the builtin `imghdr` may be missing.
Providing a tiny local implementation avoids modifying system Python. It
implements the minimal `what()` function used by some libraries.
"""
from __future__ import annotations

from typing import Optional


def what(file: Optional[str] = None, h: Optional[bytes] = None) -> Optional[str]:
    """Return a string describing the image type, or None.

    Arguments:
      file: path to file to read header from (if h is None)
      h: header bytes
    """
    if h is None:
        if file is None:
            return None
        try:
            with open(file, "rb") as f:
                h = f.read(32)
        except Exception:
            return None

    if not h:
        return None

    # JPEG
    if h[:2] == b"\xff\xd8":
        return "jpeg"
    # PNG
    if h[:8] == b"\x89PNG\r\n\x1a\n":
        return "png"
    # GIF
    if h[:6] in (b"GIF87a", b"GIF89a"):
        return "gif"
    # BMP
    if h[:2] == b"BM":
        return "bmp"
    # WebP (RIFF....WEBP)
    if h[:4] == b"RIFF" and h[8:12] == b"WEBP":
        return "webp"

    return None
