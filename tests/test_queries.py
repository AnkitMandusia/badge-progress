import unittest
from badges.queries import merged_prs

class T(unittest.TestCase):
    def test(self):
        self.assertIn('author:octocat', merged_prs('octocat'))
        self.assertRaises(ValueError, merged_prs, 'a b')

if __name__ == '__main__':
    unittest.main()
