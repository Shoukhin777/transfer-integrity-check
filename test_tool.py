# Created and owned by Shoukhin.
import hashlib
import pathlib
import tempfile
import unittest
from tool import compare,fingerprint
class Tests(unittest.TestCase):
    def setUp(self):
        self.t=tempfile.TemporaryDirectory()
        self.addCleanup(self.t.cleanup)
        self.a=pathlib.Path(self.t.name)/"first"
        self.b=pathlib.Path(self.t.name)/"second"
    def test_equal(self):
        self.a.write_bytes(b"sample")
        self.b.write_bytes(b"sample")
        self.assertTrue(compare(self.a,self.b)["match"])
    def test_different(self):
        self.a.write_bytes(b"abc")
        self.b.write_bytes(b"abd")
        self.assertFalse(compare(self.a,self.b)["match"])
    def test_empty(self):
        self.a.touch()
        self.assertEqual(fingerprint(self.a),{"bytes":0,"sha256":hashlib.sha256(b"").hexdigest()})
    def test_chunks(self):
        payload=b"1234567"*10000
        self.a.write_bytes(payload)
        self.assertEqual(fingerprint(self.a,13)["sha256"],hashlib.sha256(payload).hexdigest())
    def test_directory(self):
        with self.assertRaises(ValueError): fingerprint(self.t.name)
    def test_invalid_chunk(self):
        self.a.touch()
        for n in (0,-1,True,16*1024*1024+1):
            with self.assertRaises(ValueError): fingerprint(self.a,n)
