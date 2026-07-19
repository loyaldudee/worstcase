from data.datastore import DATASTORE
from models.account import Account
from utils.validator import is_eligible, has_active_membership

def create_membership_account(customer_id: str, membership_id: str, months: int) -> tuple:
    """Creates a new membership account for a customer if eligible."""
    customer = DATASTORE["customers"].get(customer_id)
    if not customer:
        return False, "Customer not found."

    # Rule 1: Customer age must be above 18
    if not is_eligible(customer):
        return False, f"Customer {customer.name} is under 18 and is not eligible for membership."

    # Rule 2: Only one active membership
    if has_active_membership(customer_id):
        return False, f"Customer {customer.name} already has an active membership plan."

    membership = DATASTORE["memberships"].get(membership_id)
    if not membership:
        return False, "Membership plan not found."

    # Rule 3: Wallet balance must be sufficient
    # Calculates fee including joining fee
    fee = membership.calculate_fee(months, is_renewal=False)
    if customer.wallet < fee:
        return False, f"Insufficient wallet balance. Plan fee + Joining fee: {fee:.2f}, Wallet: {customer.wallet:.2f}"

    # Deduct wallet balance
    customer.purchase(fee)

    # Generate unique account ID (e.g. ACC101, ACC102...)
    acc_id_num = len(DATASTORE["accounts"]) + 101
    account_id = f"ACC{acc_id_num}"

    account = Account(account_id, customer, membership, months, fee, "ACTIVE")
    DATASTORE["accounts"][account_id] = account
    
    return True, account

def renew_membership(account_id: str, months: int) -> tuple:
    """Renews an active membership, optionally applying renewal_offer discounts."""
    account = DATASTORE["accounts"].get(account_id)
    if not account:
        return False, "Account not found."
    
    if account.status != "ACTIVE":
        return False, "Only active memberships can be renewed."

    # Calculate renewal fee (excluding joining fee)
    fee = account.membership.calculate_fee(months, is_renewal=True)

    # Check for dynamic renewal_offer attribute on the account
    renewal_discount = getattr(account, "renewal_offer", 0.0)
    if renewal_discount > 0:
        fee -= fee * (renewal_discount / 100.0)

    # Check wallet balance
    customer = account.customer
    if customer.wallet < fee:
        return False, f"Insufficient wallet balance. Renewal fee: {fee:.2f}, Wallet: {customer.wallet:.2f}"

    # Deduct wallet balance
    customer.purchase(fee)

    # Update account
    account.months += months
    account.amount_paid += fee
    
    return True, f"Membership renewed successfully by {months} months. Charged: {fee:.2f}"

def expire_membership(account_id: str) -> bool:
    """Expires a membership account manually."""
    account = DATASTORE["accounts"].get(account_id)
    if not account:
        return False
    account.status = "EXPIRED"
    return True

def delete_membership_account(account_id: str) -> bool:
    """Deletes/closes a membership account and triggers destructor."""
    if account_id in DATASTORE["accounts"]:
        # Deleting reference to trigger __del__
        del DATASTORE["accounts"][account_id]
        return True
    return False

def get_account(account_id: str) -> Account:
    """Gets a membership account by its ID."""
    return DATASTORE["accounts"].get(account_id, None)

def get_all_accounts() -> list:
    """Returns a list of all accounts."""
    return list(DATASTORE["accounts"].values())
