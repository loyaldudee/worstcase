from data.datastore import DATASTORE
from models.customer import Customer

def add_customer(customer_id: str, name: str, age: int, phone: str, email: str, wallet: float) -> bool:
    """Adds a new customer if customer_id does not already exist."""
    if customer_id in DATASTORE["customers"]:
        return False
    
    customer = Customer(customer_id, name, age, phone, email, wallet)
    DATASTORE["customers"][customer_id] = customer
    return True

def get_customer(customer_id: str) -> Customer:
    """Retrieves a customer by ID, returning None if not found."""
    return DATASTORE["customers"].get(customer_id, None)

def get_all_customers() -> list:
    """Returns a list of all registered customers."""
    return list(DATASTORE["customers"].values())

def update_customer(customer_id: str, name: str = None, age: int = None, phone: str = None, email: str = None) -> bool:
    """Updates the details of an existing customer."""
    customer = get_customer(customer_id)
    if not customer:
        return False
    
    if name is not None:
        customer.name = name
    if age is not None:
        customer.age = age
    if phone is not None:
        customer.phone = phone
    if email is not None:
        customer.email = email
    return True

def delete_customer(customer_id: str) -> bool:
    """Deletes a customer and also removes their associated membership accounts."""
    if customer_id in DATASTORE["customers"]:
        del DATASTORE["customers"][customer_id]
        
        # Cleanup associated accounts (destructor triggers automatically when references are removed)
        account_ids_to_remove = [
            aid for aid, acc in DATASTORE["accounts"].items()
            if acc.customer.customer_id == customer_id
        ]
        for aid in account_ids_to_remove:
            del DATASTORE["accounts"][aid]
            
        return True
    return False
