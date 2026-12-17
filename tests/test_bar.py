import unittest
from badges.bar import bar

class T(unittest.TestCase):
    def test(self):
        self.assertEqual(bar(1, 2, 4), '##--')
        self.assertEqual(bar(9, 2, 4), '####')

if __name__ == '__main__':
    unittest.main()
