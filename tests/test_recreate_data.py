import unittest
from src.psprite.RecreateData import RecreateData

class TestRecreateData(unittest.TestCase):
    def test_instantiation(self):
        """
        Test that the RecreateData class can be instantiated.
        """
        rd = RecreateData(1, 7, 10, 3, 4, .1, .1)
        self.assertIsInstance(rd, RecreateData)

    def test_recreate_data(self):
        """
        Test the recreateData method with a simple case.
        """
        rd = RecreateData(1, 7, 10, 3, 4, .1, .1)
        rd.recreateData(multiprocess=False, find_first=False)
        self.assertTrue(len(rd.sols) > 0)

if __name__ == '__main__':
    unittest.main()
