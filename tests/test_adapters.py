"""Independent geometry and inventory checks for the published adapter family."""
import unittest

import numpy as np
import trimesh

from catalogue import ROOT, records
from working_archive import parse


class AdapterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.designs = [(folder,p["oobb_details"]) for folder,p in records()]

    def test_source_envelopes(self):
        for folder,d in self.designs:
            if d["kind"]=="kit":
                continue
            with self.subTest(design=folder.name):
                current = trimesh.load_mesh(folder/"3dpr.stl")
                original = trimesh.load_mesh(ROOT/"scad_output"/d["archive"]/"3dpr.stl")
                np.testing.assert_allclose(current.extents,original.extents,atol=.001)
                if d.get("fastener_type")=="nut" or d["code"]=="m2_5_countersunk":
                    self.assertLess(current.volume,original.volume)
                else:
                    self.assertAlmostEqual(current.volume,original.volume,delta=.003)

    def test_cap_taper(self):
        folder, = [f for f,d in self.designs if d["kind"]=="cap"]
        cap = trimesh.load_mesh(folder/"3dpr.stl")
        for height,inside in [(1.01,11.851),(3.99,12.149)]:
            hits = cap.ray.intersects_location([[0,0,height]],[[1,0,0]])[0]
            self.assertAlmostEqual(2*min(hits[:,0]),inside,delta=.001)

    def test_sleeve_exclusions(self):
        by_mount = {}
        for _,d in self.designs:
            if d["kind"]=="adapter":
                by_mount.setdefault(d["mount"],set()).add(d["code"])
        self.assertEqual(by_mount["to_flat"]-by_mount["to_m6"],{"m5_nut","m4_screw_wood"})
        self.assertEqual(len(by_mount["to_flat"]),7)

    def test_cap_and_adapter_names_are_distinct(self):
        for folder,d in self.designs:
            if d["kind"]=="kit":
                self.assertEqual([x["role"] for x in d["printed_pieces"]],["seat","holder","upper","lower"])
            else:
                row = parse(d["archive"])
                self.assertEqual(row["code"],d.get("legacy","cap"))
                self.assertEqual(row["diameter"],"12")

    def test_nominal_nut_relief(self):
        for _,d in self.designs:
            if d.get("fastener_type")=="nut":
                height,flats = {"m2_5_nut":(2,5),"m4_nut":(3.2,7),"m5_nut":(4,8)}[d["code"]]
                self.assertAlmostEqual(d["seat_depth"]-height,.2)
                self.assertAlmostEqual(np.sqrt(3)*d["seat_radius"]-flats,.4,delta=.01)


if __name__ == "__main__":
    unittest.main()
