import unittest
from badges.__main__ import main

class T(unittest.TestCase):
    def test(self):
        self.assertRaises(SystemExit, main, [])

if __name__ == '__main__':
    unittest.main()
