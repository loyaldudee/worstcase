class Membership:
    store_name = "FreshBasket"
    id_prefix = ""
    joining_fee = 0.0
    counter = 100

    def __init__(self, membership_id: str, membership_name: str, monthly_fee: float, discount_percentage: float):
        self.membership_id = membership_id
        self.membership_name = membership_name
        self.monthly_fee = monthly_fee  # Uses setter for validation
        self.discount_percentage = float(discount_percentage)

    @property
    def monthly_fee(self) -> float:
        return self._monthly_fee

    @monthly_fee.setter
    def monthly_fee(self, value: float) -> None:
        if value < 0:
            raise ValueError("Monthly fee cannot be negative.")
        self._monthly_fee = float(value)

    def calculate_fee(self, months: int, is_renewal: bool = False) -> float:
        raise NotImplementedError("Subclasses must implement calculate_fee")

    def __eq__(self, other) -> bool:
        if not isinstance(other, Membership):
            return NotImplemented
        return self.monthly_fee == other.monthly_fee

    def __lt__(self, other) -> bool:
        if not isinstance(other, Membership):
            return NotImplemented
        return self.monthly_fee < other.monthly_fee

    def __str__(self) -> str:
        return f"Plan: {self.membership_name} ({self.membership_id}) | Monthly Fee: {self.monthly_fee:.2f} | Discount: {self.discount_percentage:.1f}%"


class SilverMembership(Membership):
    id_prefix = "SIL-"
    joining_fee = 0.0

    def __init__(self, membership_id: str, monthly_fee: float, discount_percentage: float = 10.0):
        super().__init__(membership_id, "Silver", monthly_fee, discount_percentage)

    def calculate_fee(self, months: int, is_renewal: bool = False) -> float:
        subtotal = self.monthly_fee * months
        # Check for dynamic festival discount attribute
        festival_discount = getattr(self, "festival_discount", 0.0)
        if festival_discount > 0:
            subtotal -= subtotal * (festival_discount / 100.0)
        
        fee = subtotal
        if not is_renewal:
            fee += self.joining_fee
        return fee


class GoldMembership(Membership):
    id_prefix = "GLD-"
    joining_fee = 200.0

    def __init__(self, membership_id: str, monthly_fee: float, discount_percentage: float = 15.0):
        super().__init__(membership_id, "Gold", monthly_fee, discount_percentage)

    def calculate_fee(self, months: int, is_renewal: bool = False) -> float:
        subtotal = self.monthly_fee * months
        # Check for dynamic festival discount attribute
        festival_discount = getattr(self, "festival_discount", 0.0)
        if festival_discount > 0:
            subtotal -= subtotal * (festival_discount / 100.0)
        
        gst = 0.18 * subtotal  # 18% GST
        fee = subtotal + gst
        if not is_renewal:
            fee += self.joining_fee
        return fee


class PremiumMembership(Membership):
    id_prefix = "PRE-"
    joining_fee = 500.0
    free_gift_charge = 150.0

    def __init__(self, membership_id: str, monthly_fee: float, discount_percentage: float = 20.0):
        super().__init__(membership_id, "Premium", monthly_fee, discount_percentage)

    def calculate_fee(self, months: int, is_renewal: bool = False) -> float:
        subtotal = self.monthly_fee * months
        # Check for dynamic festival discount attribute
        festival_discount = getattr(self, "festival_discount", 0.0)
        if festival_discount > 0:
            subtotal -= subtotal * (festival_discount / 100.0)
        
        fee = subtotal + self.free_gift_charge
        if not is_renewal:
            fee += self.joining_fee
        return fee
