from contextlib import closing
import sys, tempfile, sqlite3, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'server'))
from backup import backup
class BackupTest(unittest.TestCase):
    def test_backup(self):
        with tempfile.TemporaryDirectory() as d:
            a,b=Path(d)/'a.db',Path(d)/'b.db'
            with closing(sqlite3.connect(a)) as c, c: c.execute('create table t(x)'); c.execute('insert into t values (42)')
            backup(a,b)
            with closing(sqlite3.connect(b)) as c, c: self.assertEqual(c.execute('select x from t').fetchone(),(42,))
            with self.assertRaises(ValueError): backup(a,b)
    def test_missing_source(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError): backup(Path(d)/'missing',Path(d)/'new')
