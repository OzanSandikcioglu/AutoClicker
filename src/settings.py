"""
AutoClicker - Saved Settings
Remembers the hotkeys, language, theme and click interval between runs, in
%APPDATA%/AutoClicker/settings.json.
"""

import json
import os

from src.themes import THEMES
from src.translations import TRANSLATIONS

DEFAULTS = {"hotkey": "F6", "rec_hotkey": "F5", "lang": "EN", "theme": "dark",
            "interval": ["0", "0", "0", "100"]}     # hours, min, sec, ms


def _is_key(value):
    return isinstance(value, str) and 0 < len(value) <= 30


def _is_interval(value):
    return (isinstance(value, list) and len(value) == 4
            and all(isinstance(v, str) and v.isascii() and v.isdigit()
                    and len(v) <= 6 for v in value))


_VALID = {"hotkey": _is_key, "rec_hotkey": _is_key,
          "lang": lambda v: isinstance(v, str) and v in TRANSLATIONS,
          "theme": lambda v: isinstance(v, str) and v in THEMES,
          "interval": _is_interval}


def _path():
    base = os.environ.get("APPDATA") or os.path.expanduser("~")
    return os.path.join(base, "AutoClicker", "settings.json")


def load():
    """Saved settings, with the default for anything missing or unusable."""
    result = dict(DEFAULTS)
    try:
        with open(_path(), encoding="utf-8") as f:
            saved = json.load(f)
    except (OSError, ValueError):
        return result
    if isinstance(saved, dict):
        result.update({k: saved[k] for k, valid in _VALID.items()
                       if k in saved and valid(saved[k])})
    if result["hotkey"] == result["rec_hotkey"]:
        result.update(hotkey=DEFAULTS["hotkey"], rec_hotkey=DEFAULTS["rec_hotkey"])
    return result


def save(values):
    """Write the settings. Failing to save must never stop the app."""
    path = _path()
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        # written aside first, so a crash cannot leave half a file behind
        with open(path + ".tmp", "w", encoding="utf-8") as f:
            json.dump(values, f)
        os.replace(path + ".tmp", path)
    except OSError:
        pass
