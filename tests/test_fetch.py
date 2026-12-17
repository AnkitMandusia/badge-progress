import unittest
from badges.fetch import merged_count

class T(unittest.TestCase):
    def test(self):
        self.assertEqual(merged_count('octocat', run=lambda *a, **k: '7\n'), 7)

if __name__ == '__main__':
    unittest.main()
