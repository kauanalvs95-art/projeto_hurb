import enum
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Numeric, String, func, DateTime
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base

class CurrencyType(str, enum.Enum):
    REAL = "REAL"
    FICTITIOUS = "FICTITIOUS"

class Currency(Base):
    __tablename__ = "currencies"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    code: Mapped[str] = mapped_column(String(20), unique=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    type: Mapped[CurrencyType] = mapped_column(nullable=False)
    rate: Mapped[Decimal] = mapped_column(Numeric(precision=35, scale=18), nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False
    )