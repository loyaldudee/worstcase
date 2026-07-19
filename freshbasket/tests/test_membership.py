import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import unittest
from models.membership import SilverMembership, GoldMembership, PremiumMembership

class TestMembership(unittest.TestCase):
    def test_fee_calculation(self):
        # Silver: Joining Fee = 0, monthly = 200. Fee = monthly * months
        sil = SilverMembership("SIL-101", 200.0)
        self.assertEqual(sil.calculate_fee(3, is_renewal=False), 600.0)
        self.assertEqual(sil.calculate_fee(3, is_renewal=True), 600.0)

        # Gold: Joining Fee = 200, monthly = 500. Fee = (monthly * months) + GST(18%) + Joining Fee (if not renewal)
        gld = GoldMembership("GLD-201", 500.0)
        # Subtotal = 1500. GST = 270. Joining = 200. Total (New) = 1970
        self.assertEqual(gld.calculate_fee(3, is_renewal=False), 1970.0)
        # Total (Renewal) = 1770
        self.assertEqual(gld.calculate_fee(3, is_renewal=True), 1770.0)

        # Premium: Joining Fee = 500, monthly = 800. Fee = (monthly * months) + Gift Charge(150) + Joining Fee (if not renewal)
        pre = PremiumMembership("PRE-301", 800.0)
        # Subtotal = 2400. Gift Charge = 150. Joining = 500. Total (New) = 3050
        self.assertEqual(pre.calculate_fee(3, is_renewal=False), 3050.0)
        # Total (Renewal) = 2550
        self.assertEqual(pre.calculate_fee(3, is_renewal=True), 2550.0)

    def test_monthly_fee_validation(self):
        sil = SilverMembership("SIL-101", 200.0)
        
        # Test negative fee raises ValueError
        with self.assertRaises(ValueError):
            sil.monthly_fee = -100.0
            
        sil.monthly_fee = 250.0
        self.assertEqual(sil.monthly_fee, 250.0)

if __name__ == "__main__":
    unittest.main()
