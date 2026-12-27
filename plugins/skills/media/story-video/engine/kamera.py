"""Canvas, pre-drawn background layers and the camera that moves over them."""
import cv2
import numpy as np

from engine.pustaka_cairo import cr

K = 1.1  # layers are drawn slightly larger than output so zooming stays sharp


class Bingkai:
    """Output format. `dasar` is the zoom that makes the 1080-high world fill the frame."""

    def __init__(self, nama):
        self.nama = nama
        if nama == "16:9":
            self.W, self.H, self.dasar, self.dunia = 1920, 1080, 1.0, (-173, -97, 2093, 1177)
        elif nama == "9:16":
            self.W, self.H, self.dasar, self.dunia = 1080, 1920, 1.15, (-173, -440, 2093, 1520)
        else:
            raise ValueError(f"unknown format {nama!r}: use 16:9 or 9:16")


def konteks(a):
    h, w = a.shape[:2]
    sf = cr.ImageSurface.create_for_data(memoryview(a).cast("B"), cr.FORMAT_ARGB32, w, h)
    return cr.Context(sf), sf


def gambar_lapis(fn, bingkai, blur=0):
    x0, y0, x1, y1 = bingkai.dunia
    k = K * bingkai.dasar
    w, h = int((x1 - x0) * k), int((y1 - y0) * k)
    a = np.zeros((h, w, 4), np.uint8)
    c, sf = konteks(a)
    c.scale(k, k)
    c.translate(-x0, -y0)
    fn(c)
    sf.flush()
    if blur:
        s = blur * bingkai.dasar / 4
        q = cv2.resize(a, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA)
        a = cv2.resize(cv2.GaussianBlur(q, (0, 0), s), (w, h), interpolation=cv2.INTER_LINEAR)
    return a


class Kamera:
    """x, y = the world point in the middle of the frame."""

    def __init__(self, bingkai, zoom=1., x=960, y=540):
        self.b, self.zoom, self.x, self.y = bingkai, zoom, x, y

    def _lihat(self, paralaks=1.):
        z = self.b.dasar * (1 + (self.zoom - 1) * paralaks)
        return z, 960 + (self.x - 960) * paralaks, 540 + (self.y - 540) * paralaks

    def foto(self, lapis, paralaks=1.):
        z, x, y = self._lihat(paralaks)
        x0, y0 = self.b.dunia[:2]
        k = z / (K * self.b.dasar)
        m = np.float32([[k, 0, self.b.W / 2 + (x0 - x) * z], [0, k, self.b.H / 2 + (y0 - y) * z]])
        return cv2.warpAffine(lapis, m, (self.b.W, self.b.H), flags=cv2.INTER_LINEAR,
                              borderMode=cv2.BORDER_REPLICATE)

    def pasang(self, c, paralaks=1.):
        z, x, y = self._lihat(paralaks)
        c.translate(self.b.W / 2, self.b.H / 2)
        c.scale(z, z)
        c.translate(-x, -y)

    def pandangan(self):
        """Visible world rectangle: x0, y0, x1, y1."""
        z, x, y = self._lihat()
        return (x - self.b.W / 2 / z, y - self.b.H / 2 / z, x + self.b.W / 2 / z, y + self.b.H / 2 / z)


def tumpuk(bawah, atas):
    """Alpha-composites a premultiplied layer over an opaque image."""
    sisa = cv2.merge([cv2.bitwise_not(atas[..., 3])] * 4)
    return cv2.add(cv2.multiply(bawah, sisa, scale=1 / 255), atas)
