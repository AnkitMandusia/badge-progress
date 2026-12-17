import unittest
from badges.tiers import TIERS

class T(unittest.TestCase):
    def test(self):
        self.assertTrue(all(list(v) == sorted(v) for v in TIERS.values()))

if __name__ == '__main__':
    unittest.main()
