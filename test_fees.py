import unittest
from fees import calculate_fee
class TestFeeCalculation(unittest.TestCase):
    def test_expected_result_from_brief(self):
        self.assertEqual(calculate_fee(10.00), 2.00)
        self.assertEqual(calculate_fee(5.00), 2.00)
        self.assertEqual(calculate_fee(6.00), 2.00)
        self.assertEqual(calculate_fee(100.00), 3.00)
        self.assertEqual(calculate_fee(1000.00), 30.00)
if __name__== '__main__':
           unittest.main()