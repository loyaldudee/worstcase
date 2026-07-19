class Account:
    def __init__(self, account_id: str, customer, membership, months: int, amount_paid: float, status: str = "ACTIVE"):
        self.account_id = account_id
        self.customer = customer
        self.membership = membership
        self.months = months
        self.amount_paid = amount_paid
        self.status = status  # ACTIVE or EXPIRED

    def __str__(self) -> str:
        return (f"Account ID: {self.account_id} | "
                f"Customer: {self.customer.name} ({self.customer.customer_id}) | "
                f"Plan: {self.membership.membership_name} | "
                f"Months: {self.months} | "
                f"Paid: {self.amount_paid:.2f} | "
                f"Status: {self.status}")

    def __del__(self) -> None:
        print("[ARCHIVED] Membership Closed")
