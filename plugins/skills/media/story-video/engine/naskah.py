"""Reads a scene file (YAML or JSON), checks it, and lays its lines out in time."""
import copy
import json
import os

import yaml

from engine.layanan.emosi import EMOSI
from engine.waktu import CueSalah, Lintasan, detik

FPS = 30
UMUM = {"id", "posisi", "skala", "putar", "alfa", "muncul", "hilang", "cara_muncul", "cara_hilang", "klip",
        "nempel", "lapis", "gerak"}
TOKOH = {"varian", "ekspresi", "mata", "mulut", "alis", "lirik", "kelopak", "air_mata", "tangan", "miring",
         "kepala", "hadap", "kaki", "tangan_depan", "napas"}
ADEGAN = {"id", "latar", "kamera", "isi", "naskah", "awal", "akhir", "durasi", "transisi", "subtitle",
          "efek_suara", "musik", "tegak", "catatan", "percakapan"}
BARIS = {"id", "narasi", "dialog", "oleh", "emosi", "ucap", "teks", "jeda", "mulai", "sampai", "suara", "lama",
         "mulut", "balon", "ekor", "ukuran", "potong"}
GERAK = {"nama", "mulai", "sampai", "halus"}
EFEK = {"nama", "mulai", "sampai", "keras"}
MUNCUL = ("langsung", "pop", "pudar", "naik")
HILANG = ("langsung", "pop", "pudar", "meletus")
TRANSISI = ("kelopak", "gelap")


class NaskahSalah(ValueError):
    """Carries every problem found, one per line."""


class _Loader(yaml.SafeLoader):
    pass


def _peta(loader, node, deep=False):
    hasil = {}
    for k, v in node.value:
        kunci = loader.construct_object(k, deep=True)
        if kunci in hasil:
            raise NaskahSalah(f"line {k.start_mark.line + 1}: key {kunci!r} appears twice, one would be lost")
        hasil[kunci] = loader.construct_object(v, deep=True)
    return hasil


_Loader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _peta)
# YAML 1.1 reads bare `1:30` as a number and `on`/`off` as booleans; ya/tidak are ours.
_YA = {"ya": True, "tidak": False}


def _ya_tidak(v):
    if isinstance(v, dict):
        return {k: _ya_tidak(x) if k not in ("narasi", "dialog", "teks", "ucap") else x for k, x in v.items()}
    if isinstance(v, list):
        return [_ya_tidak(x) for x in v]
    return _YA.get(v, v) if isinstance(v, str) else v


def _tegakkan(ad):
    """Applies a scene's 9:16 overrides. Overriding a value replaces it, animation included."""
    ganti = ad.get("tegak") or {}
    for id_, ubah in (ganti.get("isi") or {}).items():
        for it in ad["isi"]:
            if it["id"] == id_:
                it.update(ubah)
    for id_, ubah in (ganti.get("naskah") or {}).items():
        for b in ad["naskah"]:
            if b["id"] == id_:
                b.update(ubah)
    ad["kamera"].update(ganti.get("kamera") or {})


def baca(path, format_=None):
    """Returns the normalised scene file: every line, item and scene has an id."""
    with open(path, encoding="utf-8") as f:
        d = json.load(f) if path.endswith(".json") else yaml.load(f, _Loader)
    if not isinstance(d, dict) or not d.get("adegan"):
        raise NaskahSalah("the file needs an `adegan` list")
    d = _ya_tidak(copy.deepcopy(d))
    d["format"] = format_ or d.get("format", "16:9")
    d.setdefault("judul", os.path.splitext(os.path.basename(path))[0])
    for i, ad in enumerate(d["adegan"], 1):
        ad.setdefault("id", f"adegan{i}")
        if "percakapan" in d:
            ad.setdefault("percakapan", d["percakapan"])
        if isinstance(ad.get("latar"), str):
            ad["latar"] = {"nama": ad["latar"]}
        for k, v in (("isi", []), ("naskah", []), ("kamera", {}), ("efek_suara", []), ("transisi", {}),
                     ("awal", .3), ("akhir", .8)):
            if ad.get(k) is None:
                ad[k] = v
        for j, b in enumerate(ad["naskah"], 1):
            b.setdefault("id", f"b{j}")
            b["siapa"] = "narator" if "narasi" in b else b.get("oleh")
            b["kata"] = str(b.get("narasi") if "narasi" in b else b.get("dialog", ""))
        for it in ad["isi"]:
            it.setdefault("id", it.get("karakter") or it.get("properti"))
            g = it.get("gerak") or []
            it["gerak"] = [{"nama": x} if isinstance(x, str) else x for x in (g if isinstance(g, list) else [g])]
        if d["format"] == "9:16":
            _tegakkan(ad)
    return d


def periksa(d, kit):
    """Every mistake in the file, as readable lines. Empty when it can be rendered."""
    salah = []

    def cek(syarat, tempat, pesan):
        if not syarat:
            salah.append(f"{tempat}: {pesan}")
        return syarat

    def ada(jenis, nama, tempat):
        try:
            return kit.ambil(jenis, nama)
        except Exception as e:
            salah.append(f"{tempat}: {e}")

    def kunci(peta, boleh, tempat):
        for k in peta:
            cek(k in boleh, tempat, f"unknown key `{k}`; allowed: {', '.join(sorted(boleh))}")

    cek(d["format"] in ("16:9", "9:16"), "format", "use 16:9 or 9:16")
    lihat = set()
    for ad in d["adegan"]:
        di = ad["id"]
        cek(di not in lihat, di, "scene id used twice")
        cek(ad.get("percakapan", "balon") in ("balon", "subtitle"), di, "`percakapan` is balon or subtitle")
        lihat.add(di)
        kunci(ad, ADEGAN, di)
        if cek(ad.get("latar"), di, "needs a `latar`"):
            m = ada("latar", ad["latar"].get("nama"), di)
            if m:
                kunci(ad["latar"], {"nama"} | set(m.OPSI), f"{di}.latar")
        kunci(ad["kamera"], {"zoom", "x", "y"}, f"{di}.kamera")
        kunci(ad["transisi"], {"masuk", "keluar"}, f"{di}.transisi")
        for v in ad["transisi"].values():
            cek(v in TRANSISI, f"{di}.transisi", f"unknown {v!r}; use {', '.join(TRANSISI)}")
        ganti = ad.get("tegak") or {}
        kunci(ganti, {"isi", "naskah", "kamera"}, f"{di}.tegak")
        for k in ("isi", "naskah"):
            for x in ganti.get(k) or {}:
                cek(x in [y["id"] for y in ad[k]], f"{di}.tegak.{k}", f"no item with id {x!r}")

        id_baris = set()
        for b in ad["naskah"]:
            tb = f"{di}.{b['id']}"
            cek(b["id"] not in id_baris, tb, "line id used twice")
            id_baris.add(b["id"])
            kunci({k for k in b if k not in ("siapa", "kata")}, BARIS, tb)
            cek(b["kata"].strip(), tb, "needs `narasi` or `dialog` text")
            cek(b.get("emosi") in EMOSI, tb, f"needs an `emosi` from: {', '.join(EMOSI)}")
            if "dialog" in b and cek(b.get("oleh"), tb, "dialog needs `oleh` (who says it)"):
                ada("karakter", b["oleh"], tb)
        id_isi = set()
        for it in ad["isi"]:
            ti = f"{di}.{it['id']}"
            cek(it["id"] not in id_isi, ti, "id used twice; give one of them its own `id`")
            id_isi.add(it["id"])
            _periksa_isi(it, ti, ada, cek, kunci, id_isi)
        for e in ad["efek_suara"]:
            from engine.efek import EFEK as BUNYI, OPSI as OPSI_BUNYI
            if cek(e.get("nama") in BUNYI, f"{di}.efek_suara", f"unknown {e.get('nama')!r}; available: {', '.join(BUNYI)}"):
                kunci(e, EFEK | OPSI_BUNYI.get(e["nama"], set()), f"{di}.efek_suara")
        if not salah:
            salah += _periksa_cue(ad)
    return salah


def _periksa_isi(it, ti, ada, cek, kunci, id_isi=()):
    if "karakter" in it:
        m = ada("karakter", it["karakter"], ti)
        if m and cek(m.VARIAN, ti, "this character is a voice only and cannot be drawn"):
            varian = it.get("varian", next(iter(m.VARIAN)))
            cek(varian in m.VARIAN, ti, f"unknown varian {varian!r}; available: {', '.join(m.VARIAN)}")
        kunci(it, UMUM | TOKOH | {"karakter"}, ti)
        from engine.ekspresi import EKSPRESI
        e = it.get("ekspresi", "netral")
        for x in e.values() if isinstance(e, dict) else [e]:
            cek(x in EKSPRESI, ti, f"unknown ekspresi {x!r}; available: {', '.join(EKSPRESI)}")
        h = it.get("hadap", "depan")
        for x in h.values() if isinstance(h, dict) else [h]:
            cek(x in ("depan", "kanan", "kiri", "belakang"), ti, f"unknown hadap {x!r}")
    elif cek("properti" in it, ti, "needs `karakter` or `properti`"):
        m = ada("property", it["properti"], ti)
        if m:
            kunci(it, UMUM | {"properti", "isi"} | set(m.OPSI), ti)
        for anak in it.get("isi") or []:
            _periksa_isi(anak, f"{ti}.isi", ada, cek, kunci)
    for g in it.get("gerak") or []:
        m = ada("move", g.get("nama"), ti)
        if m:
            kunci(g, GERAK | set(m.OPSI), f"{ti}.gerak.{g['nama']}")
    cek(it.get("cara_muncul", "langsung") in MUNCUL, ti, f"cara_muncul: {', '.join(MUNCUL)}")
    cek(it.get("cara_hilang", "langsung") in HILANG, ti, f"cara_hilang: {', '.join(HILANG)}")
    if it.get("nempel"):
        siapa, _, titik = str(it["nempel"]).partition(".")
        cek(siapa in id_isi and titik in ("tangan_kiri", "tangan_kanan", "mulut", "atas"), ti,
            "nempel is `<character id above this item>.<tangan_kiri|tangan_kanan|mulut|atas>`")


def _periksa_cue(ad):
    """Resolves every cue with estimated line lengths."""
    salah = []
    try:
        j = jadwal_adegan(ad, {b["id"]: taksir(b) for b in ad["naskah"]})
    except CueSalah as e:
        return [f"{ad['id']}: {e}"]

    def jalan(v, tempat):
        if isinstance(v, dict):
            try:
                if v and all(_mirip_cue(k, j["garis"]) for k in v):
                    Lintasan(v, j["garis"], j["durasi"])
                    return
            except (CueSalah, ValueError) as e:
                salah.append(f"{ad['id']}.{tempat}: {e}")
                return
            for k, x in v.items():
                if k in ("mulai", "sampai", "muncul", "hilang") and not isinstance(x, dict):
                    try:
                        detik(x, j["garis"], j["durasi"], 0)
                    except CueSalah as e:
                        salah.append(f"{ad['id']}.{tempat}.{k}: {e}")
                elif k != "gerak" or isinstance(x, list):
                    jalan(x, f"{tempat}.{k}")
        elif isinstance(v, list):
            for x in v:
                jalan(x, tempat + (f"[{x['id']}]" if isinstance(x, dict) and "id" in x else ""))

    for k in ("kamera", "isi", "efek_suara"):
        jalan(ad[k], k)
    return salah


def _mirip_cue(k, garis):
    if isinstance(k, (int, float)):
        return True
    k = str(k)
    return k[:1] in "+0123456789" or k.startswith(("awal", "akhir")) or any(
        k == g or (k.startswith(g) and k[len(g):len(g) + 1] in ".@+- ") for g in garis)


def taksir(b):
    """Rough length of a line before its voice exists: Indonesian narration is ~14 characters/s."""
    return float(b.get("lama") or max(.7, len(b.get("ucap") or b["kata"]) / 14))


def bersuara(b):
    return b.get("suara", True) is not False


def jadwal_adegan(ad, lama):
    """Start and length of every line, and the scene's length. lama: {line id: seconds}."""
    t, garis = float(ad["awal"]), {}
    for b in ad["naskah"]:
        if "mulai" not in b:
            garis[b["id"]] = (t, lama[b["id"]])
            t += lama[b["id"]] + float(b.get("jeda", .25))
    berurut = [b for b in ad["naskah"] if "mulai" not in b]
    if berurut:
        t -= float(berurut[-1].get("jeda", .25))
    durasi = float(ad["durasi"]) if ad.get("durasi") else t + float(ad["akhir"])
    sisip = [b for b in ad["naskah"] if "mulai" in b]
    for _ in range(2):  # a line placed by cue may push the end of the scene
        for b in sisip:
            garis[b["id"]] = (detik(b["mulai"], garis, durasi), lama[b["id"]])
        ujung = max([sum(garis[b["id"]]) + .3 for b in sisip if bersuara(b)] or [0])
        durasi = max(durasi, ujung)
    n = max(1, round(durasi * FPS))
    return dict(garis=garis, durasi=n / FPS, n=n)
