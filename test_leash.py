import unittest

import leash


class LeashTest(unittest.TestCase):
    def test_allows_git_status(self):
        self.assertEqual(leash.decide("git status"), (True, "git read"))

    def test_allows_unittest_with_args(self):
        self.assertEqual(
            leash.decide("python -m unittest test_leash.py"),
            (True, "run unit tests"),
        )

    def test_denies_pipe_and_rm(self):
        self.assertEqual(leash.decide("git status | rm -rf x")[0], False)
        self.assertEqual(leash.decide("rm -rf x"), (False, "not on the allow list"))

    def test_denies_git_push(self):
        self.assertEqual(leash.decide("git push")[1], "not on the allow list")


if __name__ == "__main__":
    unittest.main()
