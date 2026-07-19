from models.membership import SilverMembership, GoldMembership, PremiumMembership


def test_fee_calculation():
    # Silver Membership
    sil = SilverMembership("SIL-101", 200.0)
    assert sil.calculate_fee(3, is_renewal=False) == 600.0
    assert sil.calculate_fee(3, is_renewal=True) == 600.0

    # Gold Membership
    gld = GoldMembership("GLD-201", 500.0)
    assert gld.calculate_fee(3, is_renewal=False) == 1970.0
    assert gld.calculate_fee(3, is_renewal=True) == 1770.0

    # Premium Membership
    pre = PremiumMembership("PRE-301", 800.0)
    assert pre.calculate_fee(3, is_renewal=False) == 3050.0
    assert pre.calculate_fee(3, is_renewal=True) == 2550.0


def test_monthly_fee_validation():
    sil = SilverMembership("SIL-101", 200.0)

    # Negative fee should raise ValueError
    try:
        sil.monthly_fee = -100.0
        assert False, "Expected ValueError"
    except ValueError:
        pass

    sil.monthly_fee = 250.0
    assert sil.monthly_fee == 250.0


if __name__ == "__main__":
    test_fee_calculation()
    test_monthly_fee_validation()
    print("All Membership tests passed!")