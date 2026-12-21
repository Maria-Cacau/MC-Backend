import unittest


class ImportTests(unittest.TestCase):
    def test_package_and_testing_import(self):
        import mc_module
        import mc_module.testing

        self.assertTrue(mc_module.__doc__)


if __name__ == "__main__":
    unittest.main()
