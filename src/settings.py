"""
AutoClicker - Saved Settings
Remembers the hotkeys between runs, in %APPDATA%/AutoClicker/settings.json.
"""

import json
import os

DEFAULTS = {"hotkey": "F6", "rec_hotkey": "F5"}


def _path():
    base = os.environ.get("APPDATA") or os.path.expanduser("~")
    return os.path.join(base, "AutoClicker", "settings.json")


def load():
    """Saved hotkeys, or the defaults if the file is missing or unusable."""
    try:
        with open(_path(), encoding="utf-8") as f:
            saved = json.load(f)
        keys = {k: saved[k] for k in DEFAULTS}
    except (OSError, ValueError, KeyError, TypeError):
        return dict(DEFAULTS)
    valid = all(isinstance(v, str) and 0 < len(v) <= 30 for v in keys.values())
    if not valid or keys["hotkey"] == keys["rec_hotkey"]:
        return dict(DEFAULTS)
    return keys


def save(hotkey, rec_hotkey):
    """Write both hotkeys. Failing to save must never stop the app."""
    path = _path()
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        # written aside first, so a crash cannot leave half a file behind
        with open(path + ".tmp", "w", encoding="utf-8") as f:
            json.dump({"hotkey": hotkey, "rec_hotkey": rec_hotkey}, f)
        os.replace(path + ".tmp", path)
    except OSError:
        pass
