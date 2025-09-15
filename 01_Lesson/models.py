from pydantic import BaseModel

class Product(BaseModel):
    id: int
    name: str
    price: float
    description: str = ""
    quantity: int = 0

    def display_info(self):
        return f"Product Name: {self.name}, Price: ${self.price:.2f}"