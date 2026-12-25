from datetime import date as Date
from sqlalchemy.orm import Mapped, mapped_column
from backend.database import Base


class ExpenseModel(Base):

    __tablename__ = "expenses"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    amount: Mapped[float]
    category: Mapped[str]
    date: Mapped[Date]  