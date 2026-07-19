from data.datastore import DATASTORE

def is_eligible(customer) -> bool:
    """Returns True if the customer is 18 years or older."""
    return customer.age >= 18

def has_active_membership(customer_id: str) -> bool:
    """Returns True if the customer has an active membership account."""
    for account in DATASTORE["accounts"].values():
        if account.customer.customer_id == customer_id and account.status == "ACTIVE":
            return True
    return False

def positive_integer(value) -> bool:
    """Checks if a value can be interpreted as a positive integer (> 0)."""
    try:
        val = int(value)
        return val > 0
    except (ValueError, TypeError):
        return False
