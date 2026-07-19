from data.datastore import DATASTORE
from models.customer import Customer
from models.membership import SilverMembership, GoldMembership, PremiumMembership

def seed_initial_data():
    """Populates the DATASTORE with initial plans and customers."""
    DATASTORE["customers"].clear()
    DATASTORE["memberships"].clear()
    DATASTORE["accounts"].clear()

    # Seed Membership plans
    sil_plan = SilverMembership("SIL-101", 200.0)
    gld_plan = GoldMembership("GLD-201", 500.0)
    pre_plan = PremiumMembership("PRE-301", 800.0)

    DATASTORE["memberships"]["SIL-101"] = sil_plan
    DATASTORE["memberships"]["GLD-201"] = gld_plan
    DATASTORE["memberships"]["PRE-301"] = pre_plan

    # Seed Customers
    c1 = Customer("CUS01", "Anita", 24, "9876543210", "anita@example.com", 3000.0)
    c2 = Customer("CUS02", "Rahul", 32, "9876543211", "rahul@example.com", 5000.0)
    c3 = Customer("CUS03", "Kavin", 16, "9876543212", "kavin@example.com", 700.0)

    DATASTORE["customers"]["CUS01"] = c1
    DATASTORE["customers"]["CUS02"] = c2
    DATASTORE["customers"]["CUS03"] = c3
