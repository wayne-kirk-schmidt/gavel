import unittest, json, tempfile
from pathlib import Path
from gavel.__main__ import build
from gavel.matter import replay,digest
from gbr import resolve

class Test(unittest.TestCase):
    def setUp(self):
        self.case=json.loads(Path("examples/delivery.json").read_text())
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out=Path(tmp.name)/"case"

    def held(self):
        self.assertFalse(build(self.case,self.out))
        self.assertFalse((self.out/"simulation.zip").exists())

    def test_history(self):
        a,b,c=replay(self.case)
        self.assertEqual(b["parent"],a["hash"])
        self.assertEqual(c["parent"],b["hash"])
        self.assertNotIn("receipt",b["affected"])
        self.assertIn("response",b["affected"])
        self.assertGreater(a["gap"],b["gap"])
        self.assertEqual(c["gap"],0)
        self.assertIn("3 days before",c["comparison"])
        original=c.pop("hash")
        self.assertEqual(original,digest(c))

    def test_export(self):
        self.assertTrue(build(self.case,self.out))
        self.assertTrue((self.out/"simulation.zip").exists())
        with self.assertRaises(FileExistsError):
            build(self.case,self.out)

    def test_unsigned(self):
        self.case["update"]["signed"]=False
        self.held()

    def test_wrong_order(self):
        self.case["update"]["order"]="PO-18"
        self.held()

    def test_missing(self):
        self.case["update"]=None
        self.held()

    def test_late(self):
        self.case["update"]["date"]="2026-05-11"
        self.held()

    def test_no_approval(self):
        self.case["review"]["approve"]=False
        self.held()

    def test_duplicate(self):
        self.case["update"]["id"]="A"
        with self.assertRaises(ValueError):
            list(replay(self.case))

    def test_weight(self):
        self.assertEqual(resolve("x",{"x":["a","b"]},{"a":"supported"},{"b":3})["gap"],.75)
