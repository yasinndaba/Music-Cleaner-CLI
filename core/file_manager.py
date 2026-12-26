"""Safe renaming, batch planning, history and undo."""

import json
from datetime import datetime
from pathlib import Path

from core.normalizer import normalize_filename

DATA_DIR = Path.home() / ".local" / "share" / "music-cleaner"
HISTORY_FILE = DATA_DIR / "history.json"


# --------------------------------------------------------------------------
# History
# --------------------------------------------------------------------------

def load_history():
    if not HISTORY_FILE.exists():
        return []
    try:
        return json.loads(HISTORY_FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return []


def save_history(history):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    HISTORY_FILE.write_text(
        json.dumps(history, indent=2), encoding="utf-8"
    )


# --------------------------------------------------------------------------
# Planning
# --------------------------------------------------------------------------

def plan_changes(files, rules, strip_artist=False):
    """Build the rename plan.

    Returns (changes, collisions):
      changes    → list of (src: Path, dst: Path)
      collisions → list of (src, dst, reason)
    """
    changes = []
    collisions = []
    planned = set()  # resolved destination paths in this batch

    for file in files:
        new_name = normalize_filename(
            file.name, rules, strip_artist=strip_artist
        )
        if new_name == file.name:
            continue

        destination = file.with_name(new_name)

        # Already on disk → never overwrite
        if destination.exists():
            collisions.append((file, destination, "destination exists"))
            continue

        # Two files targeting the same name in one batch
        key = str(destination.resolve())
        if key in planned:
            collisions.append((file, destination, "duplicate in batch"))
            continue
        planned.add(key)

        changes.append((file, destination))

    return changes, collisions


# --------------------------------------------------------------------------
# Applying
# --------------------------------------------------------------------------

def apply_changes(changes):
    """Rename src → dst for each item, re-checking existence first.

    Returns (renamed, failed):
      renamed → list of (src, dst) that succeeded
      failed  → list of (src, dst, reason)
    """
    renamed, failed = [], []
    for src, dst in changes:
        if dst.exists():
            failed.append((src, dst, "destination appeared"))
            continue
        try:
            src.rename(dst)
            renamed.append((src, dst))
        except OSError as err:
            failed.append((src, dst, str(err)))
    return renamed, failed


def record_history(renamed):
    if not renamed:
        return
    history = load_history()
    history.append({
        "date": datetime.now().isoformat(timespec="seconds"),
        "changes": [{"old": str(s), "new": str(d)} for s, d in renamed],
    })
    save_history(history)


# --------------------------------------------------------------------------
# Undo
# --------------------------------------------------------------------------

def undo_last():
    """Undo the most recent batch.

    Returns (restored, failed, total_in_batch).
    Partially-restored batches are kept with only the un-restored entries.
    """
    history = load_history()
    if not history:
        return [], [], 0

    batch = history[-1]
    changes = batch["changes"]
    restored, failed = [], []

    for change in reversed(changes):
        old = Path(change["old"])
        new = Path(change["new"])

        if not new.exists():
            failed.append((new, old, "source missing"))
            continue
        if old.exists():
            failed.append((new, old, "target exists"))
            continue
        try:
            new.rename(old)
            restored.append((new, old))
        except OSError as err:
            failed.append((new, old, str(err)))

    if failed:
        restored_new = {str(new) for new, _ in restored}
        batch["changes"] = [
            c for c in changes if c["new"] not in restored_new
        ]
        save_history(history)
    else:
        history.pop()
        save_history(history)

    return restored, failed, len(changes)