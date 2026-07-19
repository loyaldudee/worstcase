import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import unittest
from models.customer import Customer

class TestCustomer(unittest.TestCase):
    def test_customer_creation(self):
        customer = Customer("CUS99", "Test User", 25, "1234567890", "test@test.com", 1500.0)
        self.assertEqual(customer.customer_id, "CUS99")
        self.assertEqual(customer.name, "Test User")
        self.assertEqual(customer.age, 25)
        self.assertEqual(customer.phone, "1234567890")
        self.assertEqual(customer.email, "test@test.com")
        self.assertEqual(customer.wallet, 1500.0)

    def test_wallet_encapsulation(self):
        customer = Customer("CUS99", "Test User", 25, "1234567890", "test@test.com", 1000.0)
        
        # Test read-only property
        with self.assertRaises(AttributeError):
            customer.wallet = 2000.0
            
        # Test add_money
        customer.add_money(500.0)
        self.assertEqual(customer.wallet, 1500.0)
        
        with self.assertRaises(ValueError):
            customer.add_money(-100.0)
            
        # Test purchase
        customer.purchase(400.0)
        self.assertEqual(customer.wallet, 1100.0)
        
        with self.assertRaises(ValueError):
            customer.purchase(-50.0)
            
        # Test insufficient funds
        with self.assertRaises(ValueError):
            customer.purchase(2000.0)

if __name__ == "__main__":
    unittest.main()
