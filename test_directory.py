import unittest
import discover as d
from build import link

class Directory(unittest.TestCase):
    def setUp(self):
        self.item=dict(id=1,full_name='example/reports',license={'spdx_id':'MIT'},description='reporting',private=False,archived=False,disabled=False,fork=False,stargazers_count=8,pushed_at='2026-12-22T00:00:00Z')
    def test_retention(self):
        rows=d.refresh({},set(),'day1',lambda term:[self.item])
        self.assertEqual(len(rows),1)
        self.assertEqual(rows,d.refresh(rows,set(),'day2',lambda term:[]))
        rows=d.refresh(rows,set(),'day3',lambda term:[dict(self.item,full_name='test/renamed')])
        self.assertEqual(rows['1']['first'],'day1')
        self.assertEqual(rows['1']['last'],'day3')
        self.assertEqual({},d.refresh(rows,{'test/renamed'},'day4',lambda term:[]))
    def test_filters(self):
        for flag in [dict(license=None),dict(fork=True),dict(private=True),dict(archived=True),dict(disabled=True),dict(description='exploit'),dict(full_name='bad/](url)')]:
            self.assertIsNone(d.record(dict(self.item,**flag),'Tools','day',{}))
    def test_links(self):
        self.assertEqual(link('test/repo'),'https://github.com/test/repo')
        with self.assertRaises(ValueError): link('javascript:bad')
