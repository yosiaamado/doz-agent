"""Turns one scene of data into frames."""
import re

from engine.ekspresi import EKSPRESI
from engine.gambar import *  # noqa: F401,F403
from engine.gambar import back, box, cl, col, cos, cr, ease, el, lebar_teks, pi, rr, sin, text
from engine.kamera import Kamera, gambar_lapis, konteks, tumpuk
from engine.naskah import FPS, bersuara
from engine.rangka import pose_awal, tangan_santai, tokoh
from engine.waktu import Lintasan, detik, nilai, siapkan

LAMA_MUNCUL = .4
LAMA_PUTAR = .5
_TETAP = {"id", "karakter", "properti", "varian", "nempel", "lapis", "gerak", "isi", "muncul", "hilang",
          "cara_muncul", "cara_hilang", "klip", "ekspresi", "benang", "kaki", "tangan_depan"}


class _Benda:
    """One entry of `isi`, with its cues resolved."""

    def __init__(self, it, garis, durasi, kit):
        self.id, self.it = it["id"], it
        self.mulai = detik(it.get("muncul", 0), garis, durasi)
        self.selesai = detik(it["hilang"], garis, durasi) if "hilang" in it else None
        self.nilai = {k: siapkan(v, garis, durasi) for k, v in it.items() if k not in _TETAP}
        self.gerak = []
        for g in it.get("gerak") or []:
            m = kit.ambil("move", g["nama"])
            a = detik(g.get("mulai", 0), garis, durasi)
            b = detik(g["sampai"], garis, durasi) if "sampai" in g else None
            o = {**m.OPSI, **{k: v for k, v in g.items() if k not in ("nama", "mulai", "sampai", "halus")}}
            self.gerak.append((m, a, b, float(g.get("halus", .3)), o))
        if "karakter" in it:
            m = kit.ambil("karakter", it["karakter"])
            self.ciri = m.VARIAN[it.get("varian", next(iter(m.VARIAN)))]
            self.ekspresi = siapkan(it.get("ekspresi", "netral"), garis, durasi)
            self.kedip = sum(map(ord, self.id)) % 31 / 10
        else:
            m = kit.ambil("property", it["properti"])
            self.ciri, self.modul = None, m
            self.anak = [_Benda({"id": f"{self.id}.{i}", **x}, garis, durasi, kit) for i, x in enumerate(it.get("isi") or [])]

    def terlihat(self, t):
        sisa = .35 if self.it.get("cara_hilang", "langsung") != "langsung" else 0
        return t >= self.mulai and (self.selesai is None or t < self.selesai + sisa)

    def pose(self, t):
        """Resting pose + expression + the item's own values + its moves."""
        if self.ciri:
            p = pose_awal(self.ciri)
            p["napas"] = 2 * sin(t * 2.6 + self.kedip)
            p.update(EKSPRESI[nilai(self.ekspresi, t)])
            p["kaki"] = self.it.get("kaki", True) is not False
            p["tangan_depan"] = self.it.get("tangan_depan", False) is True
        else:
            p = dict(posisi=[0, 0], skala=1., putar=0., alfa=1.)
        p.update({k: nilai(v, t) for k, v in self.nilai.items()})
        p["posisi"] = list(p["posisi"])
        p["_t"] = t
        if self.ciri:
            p["ciri"] = self.ciri
            p["tangan"] = [list(x) for x in (p["tangan"] or tangan_santai(self.ciri))]
            p["kepala"] = list(p["kepala"])
            p["kedip"] = max(p["kelopak"], 1. if (t + self.kedip) % 3.1 < .13 else 0.)
            self._putar(p, t)
        for m, a, b, halus, o in self.gerak:
            if t < a or (b is not None and t > b):
                continue
            masuk = ease(t, a, a + halus) if a > 0 else 1.  # a move from 0 is already under way
            keluar = 1 - ease(t, b - halus, b) if b is not None else 1.
            m.gerak(p, t - a, masuk * keluar, o)
        return p

    def _putar(self, p, t):
        """Changing `hadap` over time turns the body instead of flipping it in one frame."""
        h = self.nilai.get("hadap")
        if not isinstance(h, Lintasan):
            return self._belakang(p)
        for (_, lama, _), (tb, baru, _) in zip(h.kunci, h.kunci[1:]):
            if tb <= t < tb + LAMA_PUTAR and lama != baru:
                u = (t - tb) / LAMA_PUTAR
                p["putar_badan"] = max(.5 if u < .9 else abs(cos(pi * u)), abs(cos(pi * u)))
                p["hadap"] = lama if u < .5 else baru
        self._belakang(p)

    @staticmethod
    def _belakang(p):
        p["belakang"] = p["hadap"] == "belakang"

    def opsi(self, p, t):
        return {**self.modul.OPSI, **{k: v for k, v in p.items() if k in self.modul.OPSI},
                **({"benang": self.it["benang"]} if "benang" in self.it else {}), "_t": t}


def _berat(s):
    """How long a text takes to say, in letters; a digit is a whole word."""
    return sum(5 if k.isdigit() else k.isalpha() for k in s) or 1


def batas_potongan(potong, lama, keras=None):
    """Seconds into the line at which each caption after the first starts.

    Letters give a first guess, counted over the voiced time only; a pause in the voice near that guess wins.
    Punctuation inside a caption is matched to a pause too, so that its pause isn't taken for the caption's end.
    """
    utuh = potong
    potong = [p for s in utuh for p in re.findall(r"[^.,:?!]+[.,:?!]*", s) or [s]]
    ujung, n = [], 0  # which borders are the ends of captions
    for s in utuh[:-1]:
        n += len(re.findall(r"[^.,:?!]+[.,:?!]*", s) or [s])
        ujung.append(n - 1)
    berat = [_berat(s) for s in potong]
    porsi = [sum(berat[:i]) / sum(berat) for i in range(1, len(berat))]
    if not keras or not any(keras):
        return [lama * porsi[i] for i in ujung]
    bunyi = [i for i, v in enumerate(keras) if v > 0]
    tebak = [bunyi[min(len(bunyi) - 1, int(p * len(bunyi)))] / FPS for p in porsi]
    sela = [(a + 1, b) for a, b in zip(bunyi, bunyi[1:]) if b - a > 3]  # silences of .1 s and more
    # cheapest way to put the borders, in order, on pauses or on their guess
    jalan = {-1: (0., [])}
    for s, x in zip(potong, tebak):
        henti, baru = s[-1:] in ".,:?!", {}
        for akhir, (biaya, isi) in jalan.items():
            pilihan = [(akhir, (.75 if henti else .3), x)]
            pilihan += [(j, abs(b / FPS - x) - .8 * min(.4, (b - a) / FPS), b / FPS)
                        for j, (a, b) in enumerate(sela) if j > akhir and abs(b / FPS - x) < 1.2]
            for j, tambah, titik in pilihan:
                if isi and titik <= isi[-1] + .1:
                    continue
                if j not in baru or biaya + tambah < baru[j][0]:
                    baru[j] = (biaya + tambah, isi + [titik])
        if not baru:
            return [lama * porsi[i] for i in ujung]
        jalan = baru
    titik = min(jalan.values())[1]
    return [titik[i] for i in ujung]


class Panggung:
    """garis: {line id: (start, length)}; suara: {line id: loudness per frame, 0..1}."""

    def __init__(self, ad, jadwal, bingkai, kit, suara=None):
        self.ad, self.b, self.n = ad, bingkai, jadwal["n"]
        self.durasi, self.garis = jadwal["durasi"], jadwal["garis"]
        self.suara = suara or {}
        lat = kit.ambil("latar", ad["latar"]["nama"])
        opsi = {**lat.OPSI, **{k: v for k, v in ad["latar"].items() if k != "nama"}}
        self.latar = [(gambar_lapis(x["gambar"], bingkai, x.get("blur", 0)), x.get("paralaks", 1.)) for x in lat.lapis(opsi)]
        self.kamera = {k: siapkan(v, self.garis, self.durasi) for k, v in ad["kamera"].items()}
        self.isi = [_Benda(it, self.garis, self.durasi, kit) for it in ad["isi"]]
        # with `percakapan: subtitle` only a line without a voice still gets a bubble
        self.dialog = [b for b in ad["naskah"] if "dialog" in b and not self._di_bawah(b)]
        self.teks = self._subtitle() if ad.get("subtitle", True) is not False else []
        sorot = bingkai.nama == "9:16" and ad.get("subtitle") != "polos"
        self.sorot = [self._kata(*x) for x in self.teks] if sorot else []

    # ---- text -------------------------------------------------------------------
    def _di_bawah(self, b):
        return "narasi" in b or (self.ad.get("percakapan") == "subtitle" and bersuara(b))

    def _subtitle(self):
        batas, hasil = (36 if self.b.nama == "16:9" else 24), []
        for b in self.ad["naskah"]:
            if not self._di_bawah(b):
                continue
            potong, kini = [], ""
            for k in str(b.get("teks") or b["kata"]).split():
                if kini and (len(kini) + len(k) > batas or (kini[-1] in ".,?!" and len(kini) > 12)):
                    potong.append(kini)
                    kini = k
                else:
                    kini = f"{kini} {k}".strip()
            potong.append(kini)
            t, lama = self.garis[b["id"]]
            batasnya = [t + x for x in b.get("potong") or batas_potongan(potong, lama, self.suara.get(b["id"]))]
            if len(batasnya) != len(potong) - 1:
                raise ValueError(f"{self.ad['id']}.{b['id']}: `potong` needs {len(potong) - 1} times, for: {' | '.join(potong)}")
            berikut = min([x for x, _ in self.garis.values() if x > t], default=1e9)
            akhir = max(t + lama, min(t + lama + .35, berikut - .3))  # gone before a cut on the next line
            for s, x, y in zip(potong, [t] + batasnya, batasnya + [akhir]):
                hasil.append((x, y, s.rstrip(",.")))
        # a line that starts early ends the caption before it
        return [(a, min([b] + [x for x, _, _ in hasil if x > a]), s) for a, b, s in hasil]

    def _kata(self, mulai, selesai, s):
        """When each word of a caption starts: by letters, counted over the frames with voice."""
        kata, bunyi = s.split(), []
        for id_, (t, lama) in self.garis.items():
            if t - .01 <= mulai < t + lama:
                keras = self.suara.get(id_) or [1.] * int(lama * FPS)
                bunyi = [t + i / FPS for i, v in enumerate(keras) if v > 0 and mulai <= t + i / FPS < selesai]
        berat = [_berat(k) for k in kata]
        return [bunyi[int(sum(berat[:i]) / sum(berat) * len(bunyi))] if bunyi else mulai for i in range(len(kata))]

    def _balon(self, c, kam, b, t):
        mulai, lama = self.garis[b["id"]]
        if "sampai" in b:
            selesai = detik(b["sampai"], self.garis, self.durasi)
        else:
            lain = [self.garis[x["id"]][0] for x in self.dialog if self.garis[x["id"]][0] > mulai]
            selesai = min([mulai + lama + .8] + [x for x in lain if x > mulai + lama - .1])
        if not mulai <= t < selesai:
            return
        k = back(t, mulai, .35) * (1 - ease(t, selesai - .15, selesai) if selesai < self.durasi - .05 else 1)
        if k <= 0:
            return
        x0, y0, x1, y1 = kam.pandangan()
        ukuran = b.get("ukuran", 54)
        baris = _bungkus(c, str(b.get("teks") or b["kata"]), ukuran, min(900, x1 - x0 - 150))
        w = max(lebar_teks(c, s, ukuran) for s in baris) + 84
        h = ukuran * 2.05 + (len(baris) - 1) * ukuran * 1.15
        titik = self.titik.get(b["oleh"], {})
        ax, ay = c.device_to_user(*titik["atas"]) if titik else (960, 400)
        ekor = b.get("ekor") or [ax, ay + 10]
        x, y = b.get("balon") or [ax + (130 if ax < (x0 + x1) / 2 else -130), ay - h / 2 - 45]
        x = cl(x, x0 + w / 2 + 34, x1 - w / 2 - 34)
        y = cl(y, y0 + h / 2 + 24, y1 - h / 2 - 24)
        c.save()
        c.translate(x, y)
        c.scale(k, k)
        c.rotate((1 - k) * .15)
        tx, ty = ekor[0] - x, ekor[1] - y
        pangkal = cl(tx * .6, -w / 2 + 60, w / 2 - 60)
        bawah = 1 if ty >= 0 else -1
        for geser, warna, a in ((7, "#000000", .16), (0, "#FFF9EC", 1)):
            c.save()
            c.translate(0, geser)
            rr(c, -w / 2, -h / 2, w, h, min(h / 2, 62))
            col(c, warna, a)
            c.fill()
            if abs(ty) > h / 2:
                c.new_path()
                c.move_to(pangkal - 26, bawah * (h / 2 - 6))
                c.line_to(pangkal + 26, bawah * (h / 2 - 6))
                c.line_to(cl(tx, -w / 2 - 60, w / 2 + 60), bawah * (h / 2 + min(60, abs(ty) - h / 2 + 6)))
                c.close_path()
                c.fill()
            c.restore()
        for i, s in enumerate(baris):
            text(c, s, 0, ukuran * .35 + (i - (len(baris) - 1) / 2) * ukuran * 1.15, ukuran, "#2B1D1A")
        self._catat(c, f"balon {b['id']}", -w / 2, -h / 2, w / 2, h / 2)
        c.restore()

    def _catat(self, c, nama, x0, y0, x1, y1):
        a, b = c.user_to_device(x0, y0), c.user_to_device(x1, y1)
        self.kotak.append((nama, min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])))

    # ---- items ------------------------------------------------------------------
    def _bicara(self, siapa, t):
        """Mouth opening from the voice itself, or a stand-in for a line without voice."""
        for b in [b for b in self.ad["naskah"] if "dialog" in b]:
            mulai, lama = self.garis[b["id"]]
            if b["oleh"] != siapa or b.get("mulut") == "diam" or not mulai <= t < mulai + lama:
                continue
            if bersuara(b) and b["id"] in self.suara:
                s = self.suara[b["id"]]
                return s[min(len(s) - 1, int((t - mulai) * FPS))]
            return .25 + .75 * abs(sin(t * 13) * cos(t * 5.1))
        return 0.

    def _gambar_benda(self, c, benda, t):
        if not benda.terlihat(t):
            return
        it, p = benda.it, benda.pose(t)
        k, alfa, lt = 1., p["alfa"], t - benda.mulai
        cara = it.get("cara_muncul", "langsung")
        if cara == "pop":
            k = back(lt, 0, LAMA_MUNCUL)
        elif cara in ("pudar", "naik"):
            alfa *= ease(lt, 0, LAMA_MUNCUL)
            p["posisi"][1] += 20 * (1 - ease(lt, 0, LAMA_MUNCUL)) if cara == "naik" else 0
        pecah = 0.
        if benda.selesai is not None and t >= benda.selesai:
            u, cara = (t - benda.selesai) / .35, it.get("cara_hilang")
            if cara == "pop":
                k *= 1 - ease(u, 0, 1)
            elif cara == "pudar":
                alfa *= 1 - ease(u, 0, 1)
            elif cara == "meletus":
                pecah = max(u, 1e-3)
        if k <= 1e-3 or alfa <= 1e-3:
            return
        c.save()
        if it.get("klip"):
            rr(c, *(list(it["klip"]) + [4])[:5])
            c.clip()
        dunia = c.get_matrix()
        x, y = p["posisi"]
        if it.get("nempel"):
            siapa, _, titik = it["nempel"].partition(".")
            if siapa not in self.titik:
                c.restore()
                return
            hx_, hy = c.device_to_user(*self.titik[siapa][titik])
            x, y = x + hx_, y + hy
        if alfa < 1:
            c.push_group()
        c.translate(x, y)
        if pecah:
            for j in range(9):
                a, r = j * 2 * pi / 9, 22 * (1 - pecah)
                el(c, (90 + 140 * pecah) * cos(a), (70 + 110 * pecah) * sin(a), r, r, "#FFFFFF")
        elif benda.ciri:
            p["skala"] *= k
            if self._bicara(it["karakter"], t):
                p["bicara"] = self._bicara(it["karakter"], t)
            titik = tokoh(c, benda.ciri, p)
            self.titik[benda.id] = self.titik[it["karakter"]] = titik
            if not p["belakang"]:
                self.kotak.append((f"muka {benda.id}", *titik["muka"]))
        else:
            c.rotate(p["putar"])
            c.scale(p["skala"] * k, p["skala"] * k)
            self._properti(c, benda, p, t, lt, dunia)
        if alfa < 1:
            c.pop_group_to_source()
            c.paint_with_alpha(alfa)
        c.restore()

    def _properti(self, c, benda, p, t, lt, dunia):
        o = benda.opsi(p, t)

        def ke_lokal(x, y):
            kini = c.get_matrix()
            c.set_matrix(dunia)
            d = c.user_to_device(x, y)
            c.set_matrix(kini)
            return c.device_to_user(*d)

        def isi(c):
            for a in benda.anak:
                self._gambar_benda(c, a, t)

        o.update(_ke_lokal=ke_lokal, _isi=isi, _catat=lambda *a: self._catat(c, *a))
        benda.modul.gambar(c, lt, o)

    # ---- frame ------------------------------------------------------------------
    def bingkai(self, n):
        """Frame n as a BGRA array. Afterwards self.kotak holds (name, x0, y0, x1, y1) in
        pixels for faces, bubbles and text."""
        t = n / FPS
        self.kotak, self.titik = [], {}
        kam = Kamera(self.b, **{k: nilai(v, t) for k, v in self.kamera.items()})
        a = None
        for i, (lapis, paralaks) in enumerate(self.latar):
            foto = kam.foto(lapis, paralaks)
            a = foto if a is None else tumpuk(a, foto)
            terakhir = i == len(self.latar) - 1
            isi = [x for x in self.isi if x.it.get("lapis", 0) == i + 1 or (terakhir and not x.it.get("lapis"))]
            if not isi and not terakhir:
                continue
            c, sf = konteks(a)
            c.save()
            kam.pasang(c, 1. if terakhir else paralaks)
            for x in isi:
                self._gambar_benda(c, x, t)
            if terakhir:
                for b in self.dialog:
                    self._balon(c, kam, b, t)
            c.restore()
            sf.flush()
        c, sf = konteks(a)
        self._transisi(c, t)
        tegak = self.b.nama == "9:16"
        for i, (x, y, s) in enumerate(self.teks):
            if x <= t < y:
                uk, py = (62, self.b.H * .74) if tegak else (56, 1012)
                w = text(c, s, self.b.W / 2, py, uk, "#FFFFFF", tepi="#1B1218", tebal_tepi=16)
                if self.sorot:
                    kata, awal = s.split(), self.sorot[i]
                    k = max([n for n, a_ in enumerate(awal) if a_ <= t], default=0)
                    kiri = self.b.W / 2 - w / 2 + lebar_teks(c, "".join(q + " " for q in kata[:k]), uk)
                    text(c, kata[k], kiri, py, uk, "#FFD23F", rata="l")
                self.kotak.append(("subtitle", self.b.W / 2 - w / 2, py - uk * .8, self.b.W / 2 + w / 2, py + uk * .2))
        sf.flush()
        return a

    def _transisi(self, c, t):
        D, tr = self.durasi, self.ad["transisi"]
        tutup = {"kelopak": 0., "gelap": 0.}
        if tr.get("masuk"):
            tutup[tr["masuk"]] = 1 - ease(t, .15, 1.) if tr["masuk"] == "kelopak" else 1 - ease(t, .05, .7)
        if tr.get("keluar") == "kelopak":
            tutup["kelopak"] = max(tutup["kelopak"], ease(t, D - .8, D - .1))
        elif tr.get("keluar"):
            tutup["gelap"] = max(tutup["gelap"], ease(t, D - .9, D - .05))
        if tutup["gelap"] > 0:
            col(c, "#0B0A12", tutup["gelap"])
            c.paint()
        k, W, H = tutup["kelopak"], self.b.W, self.b.H
        if k > 0:
            h, s = (H / 2 + 20) * k, W / 1920
            for atas in (True, False):
                c.save()
                c.translate(W / 2, 0 if atas else H)
                c.scale(s, 1 if atas else -1)
                c.new_path()
                c.move_to(-1000, -20)
                c.line_to(1000, -20)
                c.line_to(1000, h - 150 * (1 - k))
                c.curve_to(400, h + 60 * (1 - k), -400, h + 60 * (1 - k), -1000, h - 150 * (1 - k))
                c.close_path()
                col(c, "#0B0A12")
                c.fill()
                c.restore()


def _bungkus(c, s, ukuran, maks):
    if lebar_teks(c, s, ukuran) + 84 <= maks:
        return [s]
    baris, kini = [], ""
    for k in s.split():
        if kini and lebar_teks(c, f"{kini} {k}", ukuran) + 84 > maks:
            baris.append(kini)
            kini = k
        else:
            kini = f"{kini} {k}".strip()
    return baris + [kini]


def tabrakan(kotak, W, H):
    """Text over a face, text over text, or text cut off by the frame."""
    hasil = []
    teks = [k for k in kotak if not k[0].startswith("muka")]
    for i, (na, ax0, ay0, ax1, ay1) in enumerate(teks):
        if ax0 < -14 or ay0 < -14 or ax1 > W + 14 or ay1 > H + 14:  # a bubble may overshoot as it pops in
            hasil.append(f"{na} is cut off by the frame")
        for nb, bx0, by0, bx1, by1 in [k for k in kotak if k[0].startswith("muka")] + teks[i + 1:]:
            lx, ly = min(ax1, bx1) - max(ax0, bx0), min(ay1, by1) - max(ay0, by0)
            if lx > 4 and ly > 4:
                hasil.append(f"{na} covers {nb}")
    return hasil
