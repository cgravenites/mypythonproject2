import unittest

from demo.a520 import is_palindrome


class IsPalindromeTests(unittest.TestCase):
    def test_returns_true_for_palindrome(self):
        self.assertTrue(is_palindrome("racecar"))

    def test_returns_false_for_non_palindrome(self):
        self.assertFalse(is_palindrome("python"))

    def test_returns_true_for_empty_string(self):
        self.assertTrue(is_palindrome(""))


if __name__ == "__main__":
    unittest.main()
