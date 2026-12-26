"""The compiler and SDK share a local east / north / up frame in metres."""
import argparse
import json
import math
import os
from pathlib import Path

ROOT = Path(os.environ.get("TILTSHIFT_PROJECT", Path(__file__).resolve().parents[1])).resolve()
CACHE = Path(os.environ.get("TILTSHIFT_CACHE", ROOT / ".cache"))
RAW = CACHE / "raw"
OUTPUT = Path(os.environ.get("TILTSHIFT_OUT", ROOT / "tiles"))
FOOT = 1200 / 3937  # US survey foot
RAW.mkdir(parents=True, exist_ok=True)


def compact_json(data):
    return json.dumps(data,ensure_ascii=False,allow_nan=False,separators=(',',':')).encode()


def place_links(items):
    """Details are addressable, but the explorer lists named places first."""
    keys = ('id','name','center','zoom','pitch','bearing','altitude','group','frame','order')
    return [{k:p[k] for k in keys} for p in sorted(items, key=lambda p: p['group']=='detail')]


def city_arg(description):
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("city", help="folder name inside cities/")
    return parser


class City:
    def __init__(self, id, *, config=None, cache=CACHE, output=OUTPUT):
        self.path = ROOT / "cities" / id
        self.config = config if config is not None else json.loads((self.path / "city.json").read_text())
        self.id = self.config["id"]
        if self.id != id:
            raise ValueError("city.id must match the directory name")
        self.key = self.config.get("survey", id)
        self.origin = tuple(self.config["origin"])
        self.bounds = tuple(self.config["bounds"])
        self.temp = cache / id
        self.temp.mkdir(parents=True, exist_ok=True)
        self.out = output / id
        self.out.mkdir(parents=True, exist_ok=True)
        phi = math.radians(self.origin[1])
        w2 = 1 - 0.00669437999014 * math.sin(phi)**2
        self.scale = (math.pi/180 * 6378137 * math.cos(phi) / math.sqrt(w2),
                      math.pi/180 * 6378137 * (1 - 0.00669437999014) / w2**1.5)

    def xy(self, lon, lat):
        return ((lon - self.origin[0]) * self.scale[0],
                (lat - self.origin[1]) * self.scale[1])

    def ll(self, x, y):
        return (self.origin[0] + x / self.scale[0], self.origin[1] + y / self.scale[1])

    def contains(self, x, y, pad=0):
        a, b, c, d = self.bounds
        return a-pad <= x < c+pad and b-pad <= y < d+pad
