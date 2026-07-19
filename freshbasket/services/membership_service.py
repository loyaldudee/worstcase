from data.datastore import DATASTORE
from models.membership import SilverMembership, GoldMembership, PremiumMembership, Membership

def add_membership_plan(membership_id: str, plan_type: str, monthly_fee: float, discount_percentage: float) -> bool:
    """Adds a new membership plan to the store."""
    if membership_id in DATASTORE["memberships"]:
        return False
    
    plan_type_lower = plan_type.lower()
    if plan_type_lower == "silver":
        plan = SilverMembership(membership_id, monthly_fee, discount_percentage)
    elif plan_type_lower == "gold":
        plan = GoldMembership(membership_id, monthly_fee, discount_percentage)
    elif plan_type_lower == "premium":
        plan = PremiumMembership(membership_id, monthly_fee, discount_percentage)
    else:
        raise ValueError(f"Unknown membership type: {plan_type}")
        
    DATASTORE["memberships"][membership_id] = plan
    return True

def get_membership_plan(membership_id: str) -> Membership:
    """Gets a membership plan by its ID."""
    return DATASTORE["memberships"].get(membership_id, None)

def get_all_membership_plans() -> list:
    """Returns a list of all membership plans."""
    return list(DATASTORE["memberships"].values())

def apply_seasonal_discount(membership_id: str, discount_value: float = 10.0) -> bool:
    """Applies a seasonal/festival discount to a plan dynamically using setattr."""
    plan = get_membership_plan(membership_id)
    if not plan:
        return False
    setattr(plan, "festival_discount", discount_value)
    return True

def delete_membership_plan(membership_id: str) -> bool:
    """Deletes a membership plan from the store."""
    if membership_id in DATASTORE["memberships"]:
        del DATASTORE["memberships"][membership_id]
        return True
    return False
