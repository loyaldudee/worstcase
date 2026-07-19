import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import unittest
from data.datastore import DATASTORE
from data.seed_data import seed_initial_data
from services.account_service import create_membership_account

class TestAccount(unittest.TestCase):
    def setUp(self):
        seed_initial_data()

    def test_successful_membership_creation(self):
        # Anita (CUS01): Age = 24, Wallet = 3000.0
        # SIL-101 (Silver): Monthly = 200.0, Joining = 0.0. 3 Months = 600.0
        success, result = create_membership_account("CUS01", "SIL-101", 3)
        self.assertTrue(success)
        self.assertEqual(result.status, "ACTIVE")
        self.assertEqual(result.customer.customer_id, "CUS01")
        self.assertEqual(result.membership.membership_id, "SIL-101")
        self.assertEqual(result.months, 3)
        self.assertEqual(result.amount_paid, 600.0)
        # Wallet check: 3000 - 600 = 2400
        self.assertEqual(DATASTORE["customers"]["CUS01"].wallet, 2400.0)

    def test_under_age_customer_rejection(self):
        # Kavin (CUS03): Age = 16 (under 18)
        success, result = create_membership_account("CUS03", "SIL-101", 3)
        self.assertFalse(success)
        self.assertIn("under 18", result)
        # Wallet check: remains 700
        self.assertEqual(DATASTORE["customers"]["CUS03"].wallet, 700.0)

if __name__ == "__main__":
    unittest.main()
