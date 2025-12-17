from mvp.models.basemodel import BaseModel
from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy import String, Float

class Product(BaseModel):

    __tablename__ = "products"

    name: Mapped[str] = mapped_column(String(150), nullable=False)
    description: Mapped[str | None] = mapped_column(String(255), nullable=True)
    category: Mapped[str | None] = mapped_column(String(100), nullable=True)
    brand: Mapped[str | None] = mapped_column(String(100), nullable=True)

    cost_price: Mapped[float | None] = mapped_column(Float(asdecimal=True), nullable=True)
