"""Finds kit parts by name. Later folders win, so a part you made can override a built-in one.

The kit is not part of the plugin. Order: $STORY_VIDEO_HOME (default ~/.story-video), then
$STORY_VIDEO_KIT (set by the plugin's story-kit-find hook), then the video's own folder.
"""
import hashlib
import importlib.util
import os
import sys

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUMAH = os.path.abspath(os.path.expanduser(os.environ.get("STORY_VIDEO_HOME", "~/.story-video")))
MENGGAMBAR = ("ekspresi.py", "gambar.py", "kamera.py", "kit.py", "naskah.py", "panggung.py", "pustaka_cairo.py", "rangka.py",
              "render.py", "waktu.py")
KIT = os.path.abspath(os.path.expanduser(os.environ.get("STORY_VIDEO_KIT") or RUMAH))  # new parts are saved here
JENIS = ("karakter", "property", "latar", "move")
if SKILL not in sys.path:
    sys.path.insert(0, SKILL)


class KitTidakAda(KeyError):
    def __str__(self):
        return self.args[0]


class Kit:
    def __init__(self, folder_video=None):
        self.akar = list(dict.fromkeys([RUMAH, KIT])) + ([os.path.abspath(folder_video)] if folder_video else [])
        self._muat = {}

    def daftar(self, jenis):
        """{name: path of the .py}"""
        ada = {}
        for akar in self.akar:
            d = os.path.join(akar, f"kit_{jenis}")
            if os.path.isdir(d):
                for f in sorted(os.listdir(d)):
                    if f.endswith(".py") and not f.startswith("_"):
                        ada[f[:-3]] = os.path.join(d, f)
        return ada

    def ambil(self, jenis, nama):
        if (jenis, nama) not in self._muat:
            ada = self.daftar(jenis)
            if nama not in ada:
                if not ada:
                    raise KitTidakAda(f"no kit_{jenis} found in {', '.join(self.akar)}. The kit is kept outside the plugin: "
                                      "put its kit_* folders in one of these, or point STORY_VIDEO_KIT at it")
                raise KitTidakAda(f"no kit_{jenis}/{nama}.py; available: {', '.join(ada)}")
            spek = importlib.util.spec_from_file_location(f"kit_{jenis}_{nama}", ada[nama])
            modul = importlib.util.module_from_spec(spek)
            spek.loader.exec_module(modul)
            self._muat[jenis, nama] = modul
        return self._muat[jenis, nama]

    def sidik(self):
        """Changes when any drawing code changes, so stale scene renders are redone."""
        h = hashlib.sha256()
        berkas = [p for j in JENIS for p in self.daftar(j).values()]
        mesin = os.path.join(SKILL, "engine")
        berkas += [os.path.join(mesin, f) for f in MENGGAMBAR]
        for p in sorted(berkas):
            with open(p, "rb") as f:
                h.update(p.encode() + f.read())
        return h.hexdigest()
