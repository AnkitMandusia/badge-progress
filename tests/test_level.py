import unittest
from badges.level import level

class T(unittest.TestCase):
    def test(self):
        self.assertEqual(level('pull-shark', 1), 0)
        self.assertEqual(level('pull-shark', 16), 2)

if __name__ == '__main__':
    unittest.main()
