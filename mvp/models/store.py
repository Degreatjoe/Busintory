from mvp.models.basemodel import BaseModel
from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import String


class Store(BaseModel):
    """
    Store model representing a retail shop in the Busintory application.
    """

    __tablename__ = "stores"

    name: Mapped[str] = mapped_column(String(120), nullable=False)
    location: Mapped[str | None] = mapped_column(String(255), nullable=True)
    manager: Mapped[str | None] = mapped_column(String(120), nullable=True)
    contact_number: Mapped[str | None] = mapped_column(String(20), nullable=True)
    email: Mapped[str | None] = mapped_column(String(120), nullable=True)
    opening_hours: Mapped[str | None] = mapped_column(String(120), nullable=True)

    # Relationships
    inventory_items: Mapped[list["InventoryItem"]] = relationship( # type: ignore
        back_populates="store",
        cascade="all, delete-orphan",
    )

    sales: Mapped[list["Sale"]] = relationship( # type: ignore
        back_populates="store",
        cascade="all, delete-orphan",
    )
    expenses: Mapped[list["Expense"]] = relationship( # type: ignore
        back_populates="store",
        cascade="all, delete-orphan",
    )

    def __repr__(self):
        return f"<Store id={self.id} name='{self.name}'>"
