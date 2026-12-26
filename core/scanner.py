"""Recursive audio file discovery."""

from pathlib import Path


def get_music_files(folder, formats):
    """Return all files under *folder* whose suffix is in *formats*."""
    folder = Path(folder)
    if not folder.is_dir():
        return []
    formats_lower = {f.lower() for f in formats}
    return [
        f for f in folder.rglob("*")
        if f.is_file() and f.suffix.lower() in formats_lower
    ]