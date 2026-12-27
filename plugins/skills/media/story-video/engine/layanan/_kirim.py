"""POST JSON with an API key. The key only ever travels in the header, never in an error message."""
import json
import os
import time
import urllib.error
import urllib.request

from engine.layanan import SuaraGagal


def kirim(url, isi, header, kunci, jenis):
    """Returns the response body. Retries only when the service says it was too busy to do the work."""
    nilai = os.environ.get(kunci)
    if not nilai:
        raise SuaraGagal(f"set the API key in the environment variable {kunci}")
    minta = urllib.request.Request(url, json.dumps(isi).encode(), {
        header: nilai, "Content-Type": "application/json", "Accept": jenis, "User-Agent": "story-video"})
    for ke in range(4):
        try:
            with urllib.request.urlopen(minta, timeout=120) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code in (429, 503) and ke < 3:
                time.sleep(3 * 2 ** ke)
                continue
            pesan = e.read().decode("utf-8", "replace")[:400].replace(nilai, "***")
            raise SuaraGagal(f"HTTP {e.code}: {pesan}") from None
        except OSError as e:
            raise SuaraGagal(f"cannot reach the service: {e}") from None
