import unittest


class ImportTests(unittest.TestCase):
    def test_package_and_testing_import(self):
        import mc_backend
        import mc_backend.testing

        self.assertTrue(mc_backend.__doc__)


if __name__ == "__main__":
    unittest.main()
