from mvp.models.basemodel import BaseModel
from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import ForeignKey
from sqlalchemy import String, Float, DateTime, Integer
from datetime import datetime

class Expense(BaseModel):

    __tablename__ = "expenses"

    title: Mapped[str] = mapped_column(String(150), nullable=False)
    amount: Mapped[float] = mapped_column(Float(asdecimal=True), nullable=False)
    category: Mapped[str | None] = mapped_column(String(100), nullable=True)
    expense_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    notes: Mapped[str | None] = mapped_column(String(255), nullable=True)

    store_id: Mapped[int] = mapped_column(ForeignKey("stores.id"), nullable=False)

    store = relationship("Store", back_populates="expenses")