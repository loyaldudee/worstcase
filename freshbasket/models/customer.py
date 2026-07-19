from models.person import Person

class Customer(Person):
    def __init__(self, customer_id: str, name: str, age: int, phone: str, email: str, wallet: float = 0.0):
        super().__init__(customer_id, name, age, phone)
        self.customer_id = customer_id
        self.email = email
        self.__wallet = float(wallet)

    @property
    def wallet(self) -> float:
        return self.__wallet

    def add_money(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Amount to add must be positive.")
        self.__wallet += amount

    def purchase(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Purchase amount must be positive.")
        if self.__wallet < amount:
            raise ValueError("Insufficient balance in wallet.")
        self.__wallet -= amount

    def __str__(self) -> str:
        return f"Customer ID: {self.customer_id} | Name: {self.name} | Age: {self.age} | Phone: {self.phone} | Email: {self.email} | Wallet: {self.__wallet:.2f}"
