"""Named faces. Pure data, so the scene checker can read it without cairo.

mata: buka lebar tutup senang basah | mulut: datar o senyum gemetar tawa
alis: >0 frowning, <0 worried | kelopak: 0 open .. 1 closed
"""
EKSPRESI = {
    "netral": dict(),
    "senyum": dict(mulut="senyum"),
    "senang": dict(mata="senang", mulut="senyum"),
    "tawa": dict(mata="senang", mulut="tawa"),
    "kaget": dict(mata="lebar", mulut="o"),
    "tidur": dict(mata="tutup"),
    "ngantuk": dict(kelopak=.45),
    "curiga": dict(alis=.8),
    "marah": dict(alis=1.3, mulut="gemetar"),
    "sedih": dict(alis=-.8, mulut="gemetar"),
    "ragu": dict(alis=-.7),
    "haru": dict(mata="basah", mulut="gemetar", alis=-.8),
    "lega": dict(mata="tutup", mulut="senyum", alis=-.3),
}
