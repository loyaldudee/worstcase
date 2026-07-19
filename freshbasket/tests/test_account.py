from data.datastore import DATASTORE
from data.seed_data import seed_initial_data
from services.account_service import create_membership_account


def test_successful_membership_creation():
    seed_initial_data()

    success, account = create_membership_account("CUS01", "SIL-101", 3)

    assert success
    assert account.status == "ACTIVE"
    assert account.customer.customer_id == "CUS01"
    assert account.membership.membership_id == "SIL-101"
    assert account.months == 3
    assert account.amount_paid == 600.0
    assert DATASTORE["customers"]["CUS01"].wallet == 2400.0


def test_under_age_customer_rejection():
    seed_initial_data()

    success, message = create_membership_account("CUS03", "SIL-101", 3)

    assert not success
    assert "under 18" in message
    assert DATASTORE["customers"]["CUS03"].wallet == 700.0


if __name__ == "__main__":
    test_successful_membership_creation()
    test_under_age_customer_rejection()
    print("All tests passed!")