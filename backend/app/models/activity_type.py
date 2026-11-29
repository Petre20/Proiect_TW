from datetime import datetime

from sqlalchemy import(
    BigInteger,
    CheckConstraint,
    DateTime,
    ForeignKey,
    Identity,
    Index,
    String,
    UniqueConstraint,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column
from app.database import Base

class ActivityType(Base):
    __tablename__="activity_types"

    id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(),
        primary_key=True,
    )

    user_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("users.id", ondelete="CASCADE"),
    )

    name: Mapped[str] = mapped_column(String(100))
    
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
    )

    __table_args__ = (
        Index(
            "uq_activity_types_user_name_lower",
            user_id,
            func.lower(name),
            unique=True,
        ),
        UniqueConstraint(
            "id",
            "user_id",
            name="uq_activity_types_id_user_id",
        ),
        CheckConstraint(
            "btrim(name) <> ''",
            name="name_not_blank",
        ),
    )