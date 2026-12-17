import unittest
from badges.remaining import remaining

class T(unittest.TestCase):
    def test(self):
        self.assertEqual(remaining('pull-shark', 15), 1)
        self.assertEqual(remaining('pull-shark', 2000), 0)

if __name__ == '__main__':
    unittest.main()
