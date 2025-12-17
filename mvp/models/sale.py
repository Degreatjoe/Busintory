from mvp.models.basemodel import BaseModel
from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import ForeignKey
from sqlalchemy import String, Integer, Float, DateTime
from datetime import datetime

class Sale(BaseModel):

    __tablename__ = "sales"

    product_name: Mapped[str] = mapped_column(String(150), nullable=False)
    quantity: Mapped[int] = mapped_column(Integer, nullable=False)
    sale_price: Mapped[float] = mapped_column(Float(asdecimal=True), nullable=False)
    total_amount: Mapped[float] = mapped_column(Float(asdecimal=True), nullable=False)
    sale_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    store_id: Mapped[int] = mapped_column(ForeignKey("stores.id"), nullable=False)

    store = relationship("Store", back_populates="sales")