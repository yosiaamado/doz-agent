"""Finds videos whose views are far above what their channel usually gets, through the official YouTube Data API.

Every number comes from the API with the time it was read. Nothing here estimates.
"""
import datetime
import json
import os
import re
import statistics
import sys
import urllib.error
import urllib.parse
import urllib.request

from engine.kit import RUMAH

KUNCI = "YOUTUBE_API_KEY"
URL = "https://www.googleapis.com/youtube/v3/"


class RisetGagal(RuntimeError):
    pass


def _minta(apa, **p):
    kunci = os.environ.get(KUNCI)
    if not kunci:
        raise RisetGagal(f"set a YouTube Data API key in the environment variable {KUNCI} (free; Google Cloud console)")
    r = urllib.request.Request(URL + apa + "?" + urllib.parse.urlencode(p), headers={"X-goog-api-key": kunci})
    try:
        with urllib.request.urlopen(r, timeout=30) as f:
            return json.load(f)
    except urllib.error.HTTPError as e:
        raise RisetGagal(f"YouTube API {e.code}: {e.read().decode('utf-8', 'replace')[:300].replace(kunci, '***')}") from None
    except OSError as e:
        raise RisetGagal(f"cannot reach the YouTube API: {e}") from None


def _video(ids):
    hasil = []
    for i in range(0, len(ids), 50):
        hasil += _minta("videos", part="snippet,statistics,contentDetails", id=",".join(ids[i:i + 50]), maxResults=50)["items"]
    return [v for v in hasil if "viewCount" in v["statistics"]]


def _detik(iso):
    m = re.fullmatch(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso)
    h, j, mn, s = (int(x or 0) for x in m.groups()) if m else (0, 0, 0, 0)
    return h * 86400 + j * 3600 + mn * 60 + s


def cari(kata, hari=365, maks=25, pembanding=30):
    """One search costs 100 of the 10,000 free units a day; each channel looked at costs about 2."""
    sejak = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=hari)).strftime("%Y-%m-%dT%H:%M:%SZ")
    r = _minta("search", part="id", q=kata, type="video", order="viewCount", regionCode="ID", relevanceLanguage="id",
               publishedAfter=sejak, maxResults=maks)
    ids = [x["id"]["videoId"] for x in r.get("items", [])]
    video = _video(ids) if ids else []
    kanal_id = sorted({v["snippet"]["channelId"] for v in video})
    kanal = {k["id"]: k for k in (_minta("channels", part="statistics,contentDetails", id=",".join(kanal_id),
                                         maxResults=50)["items"] if kanal_id else [])}
    biasa = {}
    for id_, k in kanal.items():
        daftar = k["contentDetails"]["relatedPlaylists"].get("uploads")
        try:
            isi = _minta("playlistItems", part="contentDetails", playlistId=daftar, maxResults=pembanding)["items"]
        except RisetGagal as e:
            if "404" not in str(e):
                raise
            isi = []
        biasa[id_] = {v["id"]: int(v["statistics"]["viewCount"]) for v in _video([x["contentDetails"]["videoId"] for x in isi])}
    hasil = []
    for v in video:
        s, k = v["snippet"], v["snippet"]["channelId"]
        lain = [n for i, n in biasa.get(k, {}).items() if i != v["id"]]
        tonton, tengah = int(v["statistics"]["viewCount"]), statistics.median(lain) if len(lain) >= 5 else None
        hasil.append(dict(
            judul=s["title"], link=f"https://www.youtube.com/watch?v={v['id']}", kanal=s["channelTitle"], terbit=s["publishedAt"][:10],
            detik=_detik(v["contentDetails"].get("duration", "")), tonton=tonton,
            suka=int(v["statistics"]["likeCount"]) if "likeCount" in v["statistics"] else None,
            komentar=int(v["statistics"]["commentCount"]) if "commentCount" in v["statistics"] else None,
            pelanggan=int(kanal[k]["statistics"]["subscriberCount"]) if k in kanal and "subscriberCount" in kanal[k]["statistics"] else None,
            kanal_median=tengah, kanal_rata=round(statistics.mean(lain)) if tengah is not None else None, pembanding=len(lain),
            kali=round(tonton / tengah, 1) if tengah else None))
    return sorted(hasil, key=lambda x: -(x["kali"] or 0))


def jalankan(kata, hari):
    waktu, simpan = datetime.datetime.now(datetime.timezone.utc), []
    for k in kata:
        try:
            hasil = cari(k, hari)
        except RisetGagal as e:
            print(e, file=sys.stderr)
            return 2
        simpan.append(dict(kata=k, hari=hari, hasil=hasil))
        print(f"\n## {k} (last {hari} days, {len(hasil)} videos)")
        for x in hasil[:12]:
            kali = f"{x['kali']:>6}x" if x["kali"] else "      ?"
            print(f"{kali}  {x['tonton']:>11,} views  usual {x['kanal_median'] or 0:>10,.0f}  {x['detik']:>5}s  {x['terbit']}  "
                  f"{x['kanal']} | {x['judul']}\n         {x['link']}")
    d = os.path.join(RUMAH, "riset")
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, f"{waktu:%Y-%m-%d}-{re.sub(r'[^a-z0-9]+', '-', kata[0].lower()).strip('-')[:40]}.json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(dict(sumber="YouTube Data API v3", dibaca=waktu.isoformat(timespec="seconds"),
                       arti="kali = tonton / kanal_median; kanal_median = median views of the channel's latest uploads", cari=simpan),
                  f, ensure_ascii=False, indent=1)
    print(f"\nread {waktu:%Y-%m-%d %H:%M} UTC, saved: {p}")
    return 0
