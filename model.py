from pydantic import BaseModel, Field
from uuid import UUID, uuid4 # Import uuid4

class Product(BaseModel):
    # This tells Python: "Use a new random UUID by default"
    id: UUID = Field(default_factory=uuid4)
    name: str = Field(max_length=20)
    description: str = Field(max_length=100)
    price: float = Field(gt=0)
    quantity: int = Field(gt=0)