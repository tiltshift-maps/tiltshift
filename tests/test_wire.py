import gzip
from pathlib import Path
from random import Random
from tempfile import TemporaryDirectory
import unittest

from optimize import build, optimize, run
from tile import Tile
from wire import encode, decode


class WireTest(unittest.TestCase):
    def test_roofs_and_holes(self):
        for d in range(4):
            tile = Tile(d,-1,1)
            c = tile.x, tile.y
            outline = [
                [(c[0]+x,c[1]+y,15) for x,y in [(0,0),(5,0),(5,9),(0,9)]],
                [(c[0]+x,c[1]+y,16) for x,y in [(1,1),(1,3),(3,3),(3,1)]],
            ]
            tile.building(c,2,113,4,16,[(0,outline),(12,outline)])
            tile.bridge("primary",[(*c,2),(c[0]+5,c[1]-15,3)],10.3,2,1,20,True)
            tile.fixture(c,[1,*c,24,2,1,2,1])
            tile.label("École",*c,0)
            packed = encode(tile.data)
            self.assertEqual(decode(packed),tile.data)
            self.assertEqual(decode(tile.data),tile.data)
            with self.assertRaises(ValueError):
                decode(packed[:-1])

    def test_point_observer_skips_other_commands(self):
        tile = Tile(3,-1,0)
        tile.point("tree",-8,16,12.5,41,form=6)
        first = bytes(tile.data[-9:])
        tile.label("Canopy",-3,9,0)
        tile.point("lamp",-10,9,4.5,2)
        last = bytes(tile.data[-9:])
        for raw in (tile.data,encode(tile.data)):
            points, buildings = [], []
            self.assertEqual(decode(raw,point_commands=points,building_commands=buildings),tile.data)
            self.assertEqual(points,[first,last])
            self.assertEqual(buildings,[])

    def test_long_edges_and_corner_cache_wrap(self):
        tile = Tile(3,0,0)
        a = [(i,100+(i%15)) for i in range(500)]
        b = a[:7]+a[400:]
        tile.building((192,136),2,9,3,10,[(10,[a]),(2,[b,b])])
        self.assertEqual(decode(encode(tile.data)),tile.data)

    def test_repeated_pack_is_stable(self):
        with TemporaryDirectory() as d:
            path = Path(d)/'test.bkt'
            tile = Tile(2,0,0)
            for i in range(1200):
                x = (i%50)*18
                y = (i//50)*33
                ring = [(x,y),(x+8,y),(x+8,y+20),(x,y+20)]
                tile.building((x+4,y+10),i%4,i%256,9,29,[(29,[ring]),(31,[ring])])
            tile.save(path)
            a,b = optimize(path)
            self.assertLess(b,a)
            self.assertEqual((b,b),optimize(path))
            self.assertEqual(decode(gzip.decompress(path.read_bytes())),tile.data)

    def test_native_twin(self):
        binary = build()
        if not binary:
            self.skipTest('Needs Rust')
        tile = Tile(2,0,0)
        for i in range(1200):
            x = (i%50)*18
            y = (i//50)*33
            ring = [(x,y),(x+8,y),(x+8,y+20),(x,y+20)]
            tile.building((x+4,y+10),i%4,i%256,9,29,[(29,[ring]),(31,[ring])])
        tile.label("École",24,24,0)
        data = bytes(tile.data)
        packed = encode(data)
        self.assertEqual(run(binary,'encode',[data,b'nope',data[:-1]]),[packed,None,None])
        self.assertEqual(run(binary,'decode',[packed,data,packed[:-1]]),[data,data,None])
        with TemporaryDirectory() as d:
            files = []
            for name,with_binary in (('python',None),('native',binary)):
                path = Path(d)/f'{name}.bkt'
                tile.save(path)
                before,after = optimize(path,with_binary)
                self.assertLess(after,before)
                files.append(path.read_bytes())
            self.assertEqual(*files)
            path.write_bytes(gzip.compress(b'nope'+Random(1).randbytes(600)))
            with self.assertRaisesRegex(ValueError,'Unexpected source tile'):
                optimize(path,binary)
