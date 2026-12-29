"""Tests for plugins/skills/media/story-video. The drawing half needs the packages in
engine/requirements.txt and is skipped without them.

Run from the repo root: python -m unittest discover -s tests
"""
import glob
import importlib.util
import io
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = os.path.join(ROOT, "plugins", "skills", "media", "story-video")
CONTOH = os.path.join(SKILL, "contoh", "satu_hari_di_2008.yaml")
sys.path.insert(0, SKILL)
sys.dont_write_bytecode = True

from engine.kit import KIT, Kit  # noqa: E402
from engine.waktu import CueSalah, Lintasan, detik  # noqa: E402

ADA = all(importlib.util.find_spec(m) for m in ("numpy", "scipy", "cv2", "yaml", "soundfile")) and (
    importlib.util.find_spec("cairo") or importlib.util.find_spec("cairocffi"))
KIT_ADA = {"raka", "doni", "ibu"} <= set(Kit().daftar("karakter"))  # the kit lives outside the repo
GARIS = {"b1": (1.0, 2.0), "b2": (4.0, 1.0)}


class KitTest(unittest.TestCase):
    def test_the_plugin_ships_no_kit(self):
        self.assertEqual(glob.glob(os.path.join(SKILL, "kit_*")), [])

    @unittest.skipUnless(KIT_ADA, "no story-video kit on this machine")
    def test_every_part_has_code_and_a_description(self):
        for d in glob.glob(os.path.join(KIT, "kit_*")):
            py = {os.path.basename(p)[:-3] for p in glob.glob(os.path.join(d, "*.py"))}
            md = {os.path.basename(p)[:-3] for p in glob.glob(os.path.join(d, "*.md"))}
            with self.subTest(kit=os.path.basename(d)):
                self.assertTrue(py)
                self.assertEqual(py, md)


class CariKitTest(unittest.TestCase):
    """hooks/story-kit-find.sh"""

    def jalan(self, d, **env):
        import subprocess
        os.makedirs(os.path.join(d, "kerja", "proyek"), exist_ok=True)
        catat = os.path.join(d, "env")
        bersih = {k: v for k, v in os.environ.items() if not k.startswith("STORY_VIDEO")}
        h = subprocess.run(["bash", os.path.join(ROOT, "plugins", "hooks", "story-kit-find.sh")], capture_output=True, text=True,
                           check=True, env={**bersih, "HOME": d, "CLAUDE_PROJECT_DIR": os.path.join(d, "kerja", "proyek"),
                                            "CLAUDE_ENV_FILE": catat, **env})
        isi = ""
        if os.path.exists(catat):
            with open(catat) as f:
                isi = f.read()
            os.remove(catat)
        return h.stdout, isi

    def test_nearest_kit_wins_and_no_kit_is_silent(self):
        def bikin(*p):
            os.makedirs(os.path.join(*p, "kit_latar"))
            open(os.path.join(*p, "kit_latar", "a.py"), "w").close()
        with tempfile.TemporaryDirectory() as d:
            d = os.path.realpath(d)
            self.assertEqual(self.jalan(d), ("", ""))
            for tempat in ((d, ".story-video"), (d, "kerja", "story-video-kit"), (d, "kerja", "proyek", "story-video-kit"), (d, "kit ku")):
                bikin(*tempat)
                p = os.path.join(*tempat)
                with self.subTest(tempat=p):
                    keluar, env = self.jalan(d, **({"STORY_VIDEO_KIT": p} if "kit ku" in p else {}))
                    self.assertEqual(keluar, f"story-video kit: {p} (1 parts)\n")
                    self.assertIn("STORY_VIDEO_KIT=", env)


class CueTest(unittest.TestCase):
    def test_cues(self):
        for cue, t in ((1.5, 1.5), ("awal", 0), ("akhir-0.8", 9.2), ("b1", 1), ("b1.akhir+0.15", 3.15),
                       ("b1@50%", 2), ("b2@50%-0.1", 4.4), ("2.5", 2.5)):
            with self.subTest(cue=cue):
                self.assertAlmostEqual(detik(cue, GARIS, 10), t)

    def test_unknown_line_and_nonsense_are_refused(self):
        for cue in ("b9", "b1.tengah", "", None, "+1"):
            with self.subTest(cue=cue), self.assertRaises(CueSalah):
                detik(cue, GARIS, 10)

    def test_numbers_glide_and_names_switch(self):
        x = Lintasan({"b1": 0, "+2": 10}, GARIS, 10)
        self.assertEqual([x.di(0), x.di(2), x.di(9)], [0, 5, 10])
        e = Lintasan({0: "tidur", "b2": "kaget"}, GARIS, 10)
        self.assertEqual([e.di(3.99), e.di(4)], ["tidur", "kaget"])

    def test_positions_take_an_easing_word(self):
        x = Lintasan({0: [0, 0], 1: [10, 20, "lurus"]}, GARIS, 10)
        self.assertEqual(x.di(.5), [5, 10])

    def test_keys_out_of_order_are_refused(self):
        with self.assertRaises(CueSalah):
            Lintasan({"b2": 0, "b1": 1}, GARIS, 10)


@unittest.skipUnless(ADA and KIT_ADA, "story-video packages or kit are not on this machine")
class NaskahTest(unittest.TestCase):
    def setUp(self):
        from engine import naskah
        from engine.kit import Kit
        self.naskah, self.kit = naskah, Kit()

    def baca(self, teks, **k):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "x.yaml")
            with open(p, "w", encoding="utf-8") as f:
                f.write(teks)
            return self.naskah.baca(p, **k)

    def test_the_example_is_valid_in_both_formats(self):
        for f in ("16:9", "9:16"):
            with self.subTest(format=f):
                self.assertEqual(self.naskah.periksa(self.naskah.baca(CONTOH, f), self.kit), [])

    def test_all_mistakes_are_reported_together(self):
        d = self.baca("adegan:\n- latar: bulan\n  naskah:\n  - {narasi: Halo., emosi: lapar}\n"
                      "  isi:\n  - {karakter: raka, ekspresi: bosan, warna: merah}\n")
        semua = "\n".join(self.naskah.periksa(d, self.kit))
        for x in ("bulan", "emosi", "bosan", "warna"):
            self.assertIn(x, semua)

    def test_a_cue_to_a_missing_line_is_reported(self):
        d = self.baca("adegan:\n- latar: dapur\n  naskah: [{narasi: Halo., emosi: datar}]\n"
                      "  isi: [{properti: wajan, muncul: b7}]\n")
        self.assertIn("b7", "\n".join(self.naskah.periksa(d, self.kit)))

    def test_a_repeated_key_is_refused(self):
        with self.assertRaises(self.naskah.NaskahSalah):
            self.baca("adegan:\n- id: a\n  id: b\n")

    def test_scene_length_follows_the_voice(self):
        ad = self.baca("adegan:\n- latar: dapur\n  awal: 1\n  akhir: 1\n  naskah:\n"
                       "  - {narasi: A., emosi: datar, jeda: 0.5}\n  - {narasi: B., emosi: datar}\n")["adegan"][0]
        self.assertEqual(self.naskah.jadwal_adegan(ad, {"b1": 2, "b2": 3})["n"], 225)

    def test_every_scene_of_the_example_draws_without_text_over_faces(self):
        from engine.kamera import Bingkai
        from engine.panggung import Panggung, tabrakan
        from engine.render import susun
        for f in ("16:9", "9:16"):
            d = self.naskah.baca(CONTOH, f)
            for ad, j, _ in susun(d):
                b = Bingkai(f)
                p = Panggung(ad, j, b, self.kit)
                for n in (j["n"] // 3, j["n"] - 40 if j["n"] > 60 else 0):
                    with self.subTest(format=f, adegan=ad["id"], n=n):
                        self.assertEqual(p.bingkai(n).shape, (b.H, b.W, 4))
                        self.assertEqual(tabrakan(p.kotak, b.W, b.H), [])


class RisetTest(unittest.TestCase):
    def test_outliers_are_measured_against_the_channels_own_median(self):
        from unittest import mock
        from engine import riset

        def video(id_, n, kanal="K"):
            return {"id": id_, "snippet": {"title": id_, "channelId": kanal, "channelTitle": kanal, "publishedAt": "2026-10-01T00:00:00Z"},
                    "statistics": {"viewCount": str(n)}, "contentDetails": {"duration": "PT1M5S"}}
        semua = {"hit": video("hit", 9000), "sepi": video("sepi", 50, "L"), **{f"v{i}": video(f"v{i}", 100 * i) for i in range(1, 6)}}

        def minta(apa, **p):
            if apa == "search":
                return {"items": [{"id": {"videoId": x}} for x in ("sepi", "hit")]}
            if apa == "videos":
                return {"items": [semua[x] for x in p["id"].split(",") if x]}
            if apa == "channels":
                return {"items": [{"id": k, "statistics": {}, "contentDetails": {"relatedPlaylists": {"uploads": k}}} for k in "KL"]}
            isi = ["hit", "v1", "v2", "v3", "v4", "v5"] if p["playlistId"] == "K" else ["sepi"]
            return {"items": [{"contentDetails": {"videoId": x}} for x in isi]}
        with mock.patch.object(riset, "_minta", minta):
            a, b = riset.cari("x")
        self.assertEqual((a["judul"], a["kanal_median"], a["kali"], a["detik"]), ("hit", 300, 30.0, 65))
        self.assertIsNone(b["kali"])  # one upload is nothing to compare with

    def test_no_key_means_no_numbers(self):
        from unittest import mock
        from engine import riset
        with mock.patch.dict(os.environ), self.assertRaisesRegex(riset.RisetGagal, riset.KUNCI):
            os.environ.pop(riset.KUNCI, None)
            riset.cari("x")


@unittest.skipUnless(ADA, "story-video packages are not installed")
class MusikTest(unittest.TestCase):
    def test_a_silent_last_scene_gets_no_closing_chord(self):
        from engine.efek import SR
        from engine.musik import buat
        akhir = {s: abs(buat(30, [(0, "normal"), (15, s)])[int(28.1 * SR):30 * SR]).max() for s in ("mati", "normal")}
        self.assertLess(akhir["mati"], 1e-6)
        self.assertGreater(akhir["normal"], .01)


@unittest.skipUnless(ADA, "story-video packages are not installed")
class ThumbnailTest(unittest.TestCase):
    def test_a_thumbnail_is_a_full_size_picture(self):
        import cv2
        from unittest import mock
        from engine.naskah import baca
        from engine.render import gambar, susun
        with tempfile.TemporaryDirectory() as d, mock.patch.dict(os.environ, {"STORY_VIDEO_KIT": d}):
            os.makedirs(os.path.join(d, "kit_latar"))
            with open(os.path.join(d, "kit_latar", "polos.py"), "w") as f:
                f.write("OPSI = {}\n\n\ndef lapis(o):\n    return [{'gambar': lambda c: None}]\n")
            naskah, tujuan = os.path.join(d, "thumbnail.yaml"), os.path.join(d, "t.png")
            with open(naskah, "w") as f:
                f.write("adegan:\n  - {latar: polos, durasi: 1.0}\n")
            ad, j, _ = susun(baca(naskah, "9:16"))[0]
            self.assertEqual(gambar(ad, j, "9:16", d, tujuan, .5), [])
            self.assertEqual(cv2.imread(tujuan).shape, (1920, 1080, 3))


@unittest.skipUnless(ADA, "story-video packages are not installed")
class PenutupTest(unittest.TestCase):
    def test_a_closing_is_joined_behind_the_last_scene(self):
        import subprocess
        from engine import render
        ff = ["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i"]
        kode = ["-r", "30", "-c:v", "libx264", "-pix_fmt", "yuv420p"]
        with tempfile.TemporaryDirectory() as d:
            p = lambda n: os.path.join(d, n)
            subprocess.run(ff + ["color=red:s=90x160:r=30:d=1", *kode, p("a.mp4")], check=True)
            subprocess.run(ff + ["anullsrc=r=48000:cl=stereo", "-t", "1", p("a.wav")], check=True)
            subprocess.run(ff + ["color=blue:s=90x160:r=30:d=2", "-f", "lavfi", "-i", "sine=440:r=48000:d=2", "-ac", "2", *kode, p("z.mp4")], check=True)
            render.gabung([p("a.mp4")], p("a.wav"), p("jadi.mp4"), p("z.mp4"))
            import cv2
            import numpy as np
            v, warna = cv2.VideoCapture(p("jadi.mp4")), []
            while True:
                ada, a = v.read()
                if not ada:
                    break
                warna.append("BGR"[int(a.mean((0, 1)).argmax())])
            v.release()
            self.assertEqual("".join(warna), "R" * 30 + "B" * 60)
            x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p("jadi.mp4"), "-ac", "1", "-ar", "8000", "-f", "f32le", "-"],
                                             capture_output=True, check=True).stdout, "<f4")
            self.assertLess(abs(x[:7000]).max(), .001)
            self.assertGreater(abs(x[9000:23000]).max(), .05)


@unittest.skipUnless(ADA, "story-video packages are not installed")
class SubtitleTest(unittest.TestCase):
    KERAS = [1.] * 15 + [0.] * 9 + [1.] * 36  # half a second of voice, a pause, 1.2 s of voice

    def test_captions_change_at_the_pause_of_the_voice(self):
        from engine.panggung import batas_potongan
        teks = ["Aku balik lagi,", "terus dia pergi."]
        self.assertAlmostEqual(batas_potongan(teks, 2.)[0], 1., delta=.1)
        self.assertAlmostEqual(batas_potongan(teks, 2., self.KERAS)[0], .8, delta=.01)

    def test_the_spoken_word_is_found_over_the_voiced_time(self):
        from engine.panggung import Panggung
        p = Panggung.__new__(Panggung)
        p.garis, p.suara = {"b1": (1., 2.)}, {"b1": self.KERAS}
        awal = p._kata(1., 3., "abcde fghij klmno")
        self.assertEqual([round(x, 2) for x in awal], [1., 1.87, 2.43])  # the pause is skipped

    def test_dialogue_can_be_a_subtitle_unless_it_has_no_voice(self):
        from engine.panggung import Panggung
        p = Panggung.__new__(Panggung)
        suara, diam = {"dialog": "x"}, {"dialog": "x", "suara": False}
        for cara, harap in (("subtitle", (True, False)), ("balon", (False, False))):
            p.ad = {"percakapan": cara}
            self.assertEqual((p._di_bawah(suara), p._di_bawah(diam)), harap)

    def test_a_voice_without_pauses_and_a_single_caption(self):
        from engine.panggung import batas_potongan
        self.assertAlmostEqual(batas_potongan(["abcd efgh", "abcd efgh"], 2., [1.] * 60)[0], 1., delta=.05)
        self.assertEqual(batas_potongan(["abcd"], 2., self.KERAS), [])


@unittest.skipUnless(ADA, "story-video packages are not installed")
class ArsipTest(unittest.TestCase):
    def test_episodes_of_a_series_are_compared_with_each_other(self):
        from engine import arsip
        with tempfile.TemporaryDirectory() as d:
            for nama, berkas in (("01-a", "naskah.yaml"), ("02-b", "naskah.yaml")):
                p = os.path.join(d, "seri [1]", "episode", nama, berkas)
                os.makedirs(os.path.dirname(p), exist_ok=True)
                with open(p, "w", encoding="utf-8") as f:
                    f.write(f"judul: {nama}\nadegan: [{{latar: x, naskah: [{{narasi: Halo, emosi: datar}}]}}]\n")
            kini = os.path.join(d, "seri [1]", "episode", "02-b", "naskah.yaml")
            judul = [x["judul"] for p, x in arsip._lama(kini) if p.startswith(d)]
        self.assertEqual(judul, ["01-a"])

    def test_script_md_is_written_and_a_difference_is_noticed(self):
        import contextlib
        from engine import cerita
        with tempfile.TemporaryDirectory() as d:
            p, s = os.path.join(d, "naskah.yaml"), os.path.join(d, "script.md")
            with open(p, "w", encoding="utf-8") as f:
                f.write("judul: Uji\nadegan: [{id: a, latar: x, catatan: Malam., naskah: [{dialog: Halo, oleh: dito, emosi: datar}]}]\n")
            self.assertFalse(cerita._script_beda(p))  # no script.md yet
            self.assertEqual(cerita._mp4({"judul": "Lantai 19", "format": "9:16"}, d), os.path.join(d, "Lantai_19_9x16.mp4"))
            with contextlib.redirect_stdout(io.StringIO()):
                cerita._simpan(p)
            with open(s, encoding="utf-8") as f:
                isi = f.read()
            self.assertIn("- `b1` **DITO** (datar): Halo", isi)
            self.assertFalse(cerita._script_beda(p))
            with open(s, "w", encoding="utf-8") as f:
                f.write(isi.replace("Halo", "Hai"))
            self.assertTrue(cerita._script_beda(p))


@unittest.skipUnless(ADA, "story-video packages are not installed")
class QcTest(unittest.TestCase):
    def test_numbers_and_punctuation_do_not_count_as_differences(self):
        from engine.qc import mirip, polos, terbilang
        for n, kata in ((11, "sebelas"), (17, "tujuh belas"), (105, "seratus lima"), (1_250_000, "satu juta dua ratus lima puluh ribu"),
                        (2008, "dua ribu delapan")):
            self.assertEqual(terbilang(n), kata)
        self.assertEqual(polos("Rp30.000, lunas!"), "tiga puluh ribu rupiah lunas")
        self.assertEqual(mirip("Juli, dua ribu delapan.", "Juli 2008"), 1)
        self.assertLess(mirip("Lalu kamu ke dapur.", "Harga emas naik."), .8)

    def test_a_late_or_missing_voice_is_measured(self):
        import numpy as np
        from engine.efek import SR
        from engine.qc import cari_suara
        rng = np.random.default_rng(1)
        klip, campur = rng.normal(0, .1, SR), rng.normal(0, .02, 5 * SR)
        campur[int(2.3 * SR):int(2.3 * SR) + SR] += klip
        telat, jelas = cari_suara(campur, klip, 2)
        self.assertAlmostEqual(telat, .3, places=3)
        self.assertGreater(jelas, .9)
        self.assertLess(cari_suara(campur, klip, .7)[1], .3)
        self.assertLess(cari_suara(campur, klip, 4.8)[1], .3)  # runs past the end of the sound


@unittest.skipUnless(ADA and KIT_ADA, "story-video packages or kit are not on this machine")
class SuaraTest(unittest.TestCase):
    def test_a_paid_service_is_refused_without_consent(self):
        from engine import layanan, naskah, suara
        from engine.kit import Kit
        for nama in layanan.NAMA:
            if not layanan.ambil(nama).BAYAR:
                continue
            with self.subTest(layanan=nama), tempfile.TemporaryDirectory() as d:
                with self.assertRaisesRegex(layanan.SuaraGagal, "paid"):
                    suara.buat(naskah.baca(CONTOH), Kit(), d, paksa=nama, catat=lambda *_: None)

    def test_paid_services_speak_their_documented_format(self):
        """Recorded shapes from the official docs (2026-12-27); no network, no real key."""
        import base64
        import json
        import urllib.error
        import wave
        from unittest import mock
        from engine.layanan import SuaraGagal, _kirim, elevenlabs, gemini
        from engine.layanan.emosi import EMOSI
        wav = io.BytesIO()
        with wave.open(wav, "wb") as w:
            w.setnchannels(1), w.setsampwidth(2), w.setframerate(24000), w.writeframes(b"\1\0" * 2400)
        gem = json.dumps({"steps": [{"type": "model_output", "content": [
            {"type": "audio", "data": base64.b64encode(wav.getvalue()).decode()}]}]}).encode()
        ctx = dict(siapa="ibu")
        with tempfile.TemporaryDirectory() as d, mock.patch.dict(
                os.environ, {elevenlabs.KUNCI: "rahasia", gemini.KUNCI: "rahasia"}):
            p = os.path.join(d, "a.wav")
            for lyn, s, balas in ((elevenlabs, {"voice_id": "v1"}, b"\1\0" * 2400), (gemini, {"voice": "Kore"}, gem)):
                with self.subTest(layanan=lyn.__name__), mock.patch.object(
                        _kirim.urllib.request, "urlopen", return_value=io.BytesIO(balas)) as buka:
                    lyn.buat("Udah makan?", s, EMOSI["hangat"], p, ctx)
                    kirim = buka.call_args[0][0]
                    self.assertIn("Udah makan?", kirim.data.decode())
                    self.assertNotIn("rahasia", kirim.full_url + kirim.data.decode())
                    with wave.open(p) as w:
                        self.assertEqual((w.getframerate(), w.getnframes()), (24000, 2400))
            tolak = urllib.error.HTTPError("u", 401, "no", {}, io.BytesIO(b"bad key rahasia"))
            with mock.patch.object(_kirim.urllib.request, "urlopen", side_effect=tolak):
                with self.assertRaises(SuaraGagal) as e:
                    gemini.buat("a", {}, EMOSI["datar"], p, ctx)
            self.assertNotIn("rahasia", str(e.exception))
            with self.assertRaisesRegex(SuaraGagal, "voice_id"):
                elevenlabs.buat("a", {}, EMOSI["datar"], p, ctx)


if __name__ == "__main__":
    unittest.main()
