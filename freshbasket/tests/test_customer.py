from models.customer import Customer


def test_customer_creation():
    customer = Customer(
        "CUS99",
        "Test User",
        25,
        "1234567890",
        "test@test.com",
        1500.0
    )

    assert customer.customer_id == "CUS99"
    assert customer.name == "Test User"
    assert customer.age == 25
    assert customer.phone == "1234567890"
    assert customer.email == "test@test.com"
    assert customer.wallet == 1500.0


def test_wallet_encapsulation():
    customer = Customer(
        "CUS99",
        "Test User",
        25,
        "1234567890",
        "test@test.com",
        1000.0
    )

    # Wallet should be read-only
    try:
        customer.wallet = 2000.0
        assert False, "Expected AttributeError"
    except AttributeError:
        pass

    # Add money
    customer.add_money(500.0)
    assert customer.wallet == 1500.0

    try:
        customer.add_money(-100.0)
        assert False, "Expected ValueError"
    except ValueError:
        pass

    # Purchase
    customer.purchase(400.0)
    assert customer.wallet == 1100.0

    try:
        customer.purchase(-50.0)
        assert False, "Expected ValueError"
    except ValueError:
        pass

    try:
        customer.purchase(2000.0)
        assert False, "Expected ValueError"
    except ValueError:
        pass


if __name__ == "__main__":
    test_customer_creation()
    test_wallet_encapsulation()
    print("All Customer tests passed!")