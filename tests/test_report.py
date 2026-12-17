import unittest
from badges.report import line

class T(unittest.TestCase):
    def test(self):
        self.assertIn('1 to next', line('pull-shark', 15))

if __name__ == '__main__':
    unittest.main()
