from datetime import date, datetime, time
from decimal import Decimal

from sqlalchemy import (
    BigInteger,
    CheckConstraint,
    Date,
    DateTime,
    ForeignKey,
    ForeignKeyConstraint,
    Identity,
    Index,
    Integer,
    Numeric,
    String,
    Text,
    Time,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class Activity(Base):
    __tablename__ = "activities"

    id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(),
        primary_key=True,
    )
    user_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("users.id", ondelete="CASCADE"),
    )
    activity_type_id: Mapped[int] = mapped_column(BigInteger)
    activity_date: Mapped[date] = mapped_column(Date)
    start_time: Mapped[time | None] = mapped_column(Time)
    duration_minutes: Mapped[int | None] = mapped_column(Integer)
    distance_km: Mapped[Decimal | None] = mapped_column(
        Numeric(8, 2)
    )
    intensity: Mapped[str | None] = mapped_column(String(20))
    notes: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
    )

    __table_args__ = (
        ForeignKeyConstraint(
            ["activity_type_id", "user_id"],
            ["activity_types.id", "activity_types.user_id"],
            name="fk_activities_type_owner",
        ),
        CheckConstraint(
            "duration_minutes IS NULL OR duration_minutes > 0",
            name="duration_positive",
        ),
        CheckConstraint(
            "distance_km IS NULL OR distance_km > 0",
            name="distance_positive",
        ),
        CheckConstraint(
            "intensity IS NULL OR intensity IN ('light', 'moderate', 'hard')",
            name="intensity_values",
        ),
        Index(
            "ix_activities_user_date",
            "user_id",
            "activity_date",
        ),
        Index(
            "ix_activities_activity_type_id",
            "activity_type_id",
        ),
    )