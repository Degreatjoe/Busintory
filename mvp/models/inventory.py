from mvp.models.basemodel import BaseModel
from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import String, Integer, Float, ForeignKey

class InventoryItem(BaseModel):

    __tablename__ = "inventory_items"

    name: Mapped[str] = mapped_column(String(150), nullable=False)
    description: Mapped[str | None] = mapped_column(String(255), nullable=True)
    category: Mapped[str | None] = mapped_column(String(100), nullable=True)
    brand: Mapped[str | None] = mapped_column(String(100), nullable=True)

    sku: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    quantity: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    location: Mapped[str | None] = mapped_column(String(100), nullable=True)

    supplier: Mapped[str | None] = mapped_column(String(150), nullable=True)
    cost_price: Mapped[float | None] = mapped_column(Float(asdecimal=True), nullable=True)
    retail_price: Mapped[float | None] = mapped_column(Float(asdecimal=True), nullable=True)
    reorder_level: Mapped[int | None] = mapped_column(Integer, nullable=True)

    store_id: Mapped[int] = mapped_column(ForeignKey("stores.id"), nullable=False)

    store = relationship("Store", back_populates="inventory_items")
