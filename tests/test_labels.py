import unittest
from badges.labels import label

class T(unittest.TestCase):
    def test(self):
        self.assertEqual(label('pull-shark'), 'Pull Shark')

if __name__ == '__main__':
    unittest.main()
