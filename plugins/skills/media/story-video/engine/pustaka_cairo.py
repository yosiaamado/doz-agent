"""Loads cairo with the bundled Poppins font, so text looks the same on every machine.

Import `cr` from here, never cairo directly: the font has to be registered first.
"""
import os
import sys
import tempfile

FONT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "font")
FONT = "Poppins"


def _register_font():
    if sys.platform == "win32":
        import ctypes
        for name in os.listdir(FONT_DIR):
            if name.endswith(".ttf"):
                # 0x10 = FR_PRIVATE: visible to this process only, nothing is installed.
                ctypes.windll.gdi32.AddFontResourceExW(os.path.join(FONT_DIR, name), 0x10, 0)
        return
    system = os.environ.get("FONTCONFIG_FILE", "/etc/fonts/fonts.conf")
    cache = os.path.join(tempfile.gettempdir(), f"story-video-fontcache-{os.getuid()}")
    fd, conf = tempfile.mkstemp(suffix=".conf", prefix="story-video-")
    with os.fdopen(fd, "w") as f:
        f.write('<?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "fonts.dtd"><fontconfig>'
                f'<include ignore_missing="yes">{system}</include>'
                f"<dir>{FONT_DIR}</dir><cachedir>{cache}</cachedir></fontconfig>")
    os.environ["FONTCONFIG_FILE"] = conf
    import atexit
    owner = os.getpid()
    atexit.register(lambda: os.getpid() == owner and os.path.exists(conf) and os.remove(conf))


_register_font()
try:
    import cairo as cr  # pycairo: its Windows wheels bundle the cairo DLL
except ImportError:
    import cairocffi as cr  # noqa: F401
